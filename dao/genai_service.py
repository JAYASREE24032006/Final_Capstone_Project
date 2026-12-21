from contextlib import contextmanager
from datetime import date
from decimal import Decimal, InvalidOperation

from dao.activity_log import ActivityLog
from dao.interfaces import IGenAIService
from entity import Violation
from exception.errors import (
    ActivityLogError, BudgetExceededError, InvalidInputError,
    InvalidStatusError, ModelNotApprovedError, PromptNotApprovedError,
    RecordNotFoundError, ResolutionRequiredError
)
from util.db_connection import DBConnection
from util.property_util import PropertyUtil


class GenAIService(IGenAIService):
    connection = None
    transitions = {"Draft": "InReview", "InReview": "Approved", "Approved": "Retired"}
    roles = {"Employee", "Prompt Author", "Reviewer", "AI Governance Admin"}
    tables = {
        "departments": "Departments", "users": "Users", "models": "AIModels",
        "prompts": "PromptTemplates", "tags": "Tags", "prompt_tags": "PromptTags",
        "budgets": "Budgets", "usage": "UsageEvents", "violations": "Violations"
    }

    def __init__(self, actor, connection=None, activity=None):
        self.actor = self.required(actor, "Operator", 100)
        if connection is None:
            GenAIService.connection = DBConnection.get_connection()
            connection = GenAIService.connection
        self.connection = connection
        self.activity = activity if activity is not None else ActivityLog()
        self.max_tokens = int(PropertyUtil.get_settings()["policy"]["max_tokens_per_call"])

    @staticmethod
    def required(value, label, limit):
        value = str(value).strip() if value is not None else ""
        if not value or len(value) > limit:
            raise InvalidInputError(f"{label} must contain 1 to {limit} characters.")
        return value

    @staticmethod
    def positive_int(value, label):
        try:
            number = int(str(value))
        except (ValueError, TypeError):
            raise InvalidInputError(f"{label} must be a positive integer.")
        if not 0 < number <= 2147483647:
            raise InvalidInputError(f"{label} must be a positive integer within SQL INT range.")
        return number

    @staticmethod
    def amount(value, label, places=9, allow_zero=False):
        try:
            number = Decimal(str(value))
            if not number.is_finite() or number < 0 or number > Decimal("1000000000000"):
                raise InvalidOperation
            if not allow_zero and number == 0:
                raise InvalidOperation
            rounded = number.quantize(Decimal(1).scaleb(-places))
            if rounded != number:
                raise InvalidOperation
            return rounded
        except (InvalidOperation, ValueError, TypeError):
            raise InvalidInputError(f"{label} must be a valid amount with at most {places} decimal places.")

    @staticmethod
    def parse_date(value):
        try:
            return date.fromisoformat(str(value))
        except (ValueError, TypeError):
            raise InvalidInputError("Enter a valid date in YYYY-MM-DD format.")

    @staticmethod
    def calculate_cost(tokens, price):
        tokens = GenAIService.positive_int(tokens, "Tokens")
        price = GenAIService.amount(price, "Model price", 6, True)
        return (Decimal(tokens) * price / Decimal(1000)).quantize(Decimal("0.000000001"))

    @contextmanager
    def transaction(self):
        cursor = self.connection.cursor()
        try:
            yield cursor
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise
        finally:
            cursor.close()

    @staticmethod
    def get_one(cursor, query, *params):
        row = cursor.execute(query, *params).fetchone()
        if row is None:
            raise RecordNotFoundError("Record not found.")
        return row

    @staticmethod
    def insert(cursor, table, id_column, columns, *values):
        marks = ", ".join("?" for _ in values)
        query = f"INSERT INTO {table} ({columns}) OUTPUT INSERTED.{id_column} VALUES ({marks})"
        return cursor.execute(query, *values).fetchone()[0]

    @staticmethod
    def check_unique(cursor, query, *params):
        if cursor.execute(query, *params).fetchone():
            raise InvalidInputError("Record already exists.")

    def audit(self, operation, record_id, **details):
        try:
            self.activity.log(operation, record_id, self.actor, details)
        except Exception as error:
            raise ActivityLogError(
                "SQL changes were committed, but MongoDB logging failed. Do not repeat the operation."
            ) from error

    def register_department(self, department):
        name = self.required(department.name, "Department name", 100)
        with self.transaction() as cursor:
            self.check_unique(cursor, "SELECT department_id FROM Departments WHERE name=?", name)
            record_id = self.insert(cursor, "Departments", "department_id", "name", name)
        department.department_id = record_id
        self.audit("REGISTER_DEPARTMENT", record_id, name=name)
        return record_id

    def register_user(self, user):
        name = self.required(user.name, "User name", 100)
        email = self.required(user.email, "Email", 150)
        department_id = self.positive_int(user.department_id, "Department ID")
        if "@" not in email or user.role not in self.roles:
            raise InvalidInputError("Enter a valid email and role.")
        with self.transaction() as cursor:
            self.get_one(cursor, "SELECT department_id FROM Departments WHERE department_id=?", department_id)
            self.check_unique(cursor, "SELECT user_id FROM Users WHERE email=?", email)
            record_id = self.insert(cursor, "Users", "user_id",
                                    "name,email,department_id,role", name, email, department_id, user.role)
        user.user_id = record_id
        self.audit("REGISTER_USER", record_id, name=name, department_id=department_id)
        return record_id

    def register_model(self, model):
        name = self.required(model.name, "Model name", 100)
        price = self.amount(model.price_per_1000, "Price", 6, True)
        if not isinstance(model.approved, bool):
            raise InvalidInputError("Approved must be yes or no.")
        with self.transaction() as cursor:
            self.check_unique(cursor, "SELECT model_id FROM AIModels WHERE name=?", name)
            record_id = self.insert(cursor, "AIModels", "model_id",
                                    "name,price_per_1000,approved", name, price, model.approved)
        model.model_id = record_id
        self.audit("REGISTER_MODEL", record_id, name=name, price=str(price), approved=model.approved)
        return record_id

    def create_prompt(self, prompt):
        title = self.required(prompt.title, "Prompt title", 150)
        content = self.required(prompt.content, "Prompt content", 2000)
        author_id = self.positive_int(prompt.author_id, "Author ID")
        if prompt.status != "Draft":
            raise InvalidStatusError("New prompts must start in Draft.")
        with self.transaction() as cursor:
            self.get_one(cursor, "SELECT user_id FROM Users WHERE user_id=?", author_id)
            record_id = self.insert(cursor, "PromptTemplates", "prompt_id",
                                    "title,content,author_id,status", title, content, author_id, "Draft")
        prompt.prompt_id = record_id
        self.audit("CREATE_PROMPT", record_id, title=title, status="Draft")
        return record_id

    def update_prompt(self, prompt_id, title, content):
        prompt_id = self.positive_int(prompt_id, "Prompt ID")
        title = self.required(title, "Title", 150)
        content = self.required(content, "Content", 2000)
        with self.transaction() as cursor:
            row = self.get_one(cursor, "SELECT status FROM PromptTemplates WITH (UPDLOCK,HOLDLOCK) WHERE prompt_id=?", prompt_id)
            if row[0] != "Draft":
                raise InvalidStatusError("Only Draft prompts may be edited.")
            cursor.execute("UPDATE PromptTemplates SET title=?, content=? WHERE prompt_id=?", title, content, prompt_id)
        self.audit("UPDATE_PROMPT", prompt_id, title=title)

    def change_prompt_status(self, prompt_id, status):
        prompt_id = self.positive_int(prompt_id, "Prompt ID")
        with self.transaction() as cursor:
            row = self.get_one(cursor, "SELECT status FROM PromptTemplates WITH (UPDLOCK,HOLDLOCK) WHERE prompt_id=?", prompt_id)
            if self.transitions.get(row[0]) != status or status is None:
                raise InvalidStatusError("Allowed sequence: Draft -> InReview -> Approved -> Retired.")
            cursor.execute("UPDATE PromptTemplates SET status=? WHERE prompt_id=?", status, prompt_id)
        self.audit("CHANGE_PROMPT_STATUS", prompt_id, old_status=row[0], new_status=status)

    def add_tag(self, tag):
        name = self.required(tag.name, "Tag name", 50)
        with self.transaction() as cursor:
            self.check_unique(cursor, "SELECT tag_id FROM Tags WHERE name=?", name)
            record_id = self.insert(cursor, "Tags", "tag_id", "name", name)
        tag.tag_id = record_id
        self.audit("ADD_TAG", record_id, name=name)
        return record_id

    def tag_prompt(self, prompt_id, tag_id):
        prompt_id = self.positive_int(prompt_id, "Prompt ID")
        tag_id = self.positive_int(tag_id, "Tag ID")
        with self.transaction() as cursor:
            self.get_one(cursor, "SELECT prompt_id FROM PromptTemplates WHERE prompt_id=?", prompt_id)
            self.get_one(cursor, "SELECT tag_id FROM Tags WHERE tag_id=?", tag_id)
            self.check_unique(cursor, "SELECT prompt_id FROM PromptTags WHERE prompt_id=? AND tag_id=?", prompt_id, tag_id)
            cursor.execute("INSERT INTO PromptTags(prompt_id,tag_id) VALUES (?,?)", prompt_id, tag_id)
        self.audit("TAG_PROMPT", prompt_id, tag_id=tag_id)

    @staticmethod
    def total_spent(cursor, budget_id):
        row = cursor.execute("SELECT COALESCE(SUM(cost),0) FROM UsageEvents WHERE budget_id=?", budget_id).fetchone()
        return Decimal(str(row[0]))

    def set_budget(self, budget):
        department_id = self.positive_int(budget.department_id, "Department ID")
        month = self.parse_date(budget.budget_month)
        if month.day != 1:
            raise InvalidInputError("Budget month must be the first day of the month.")
        amount = self.amount(budget.amount, "Budget")
        with self.transaction() as cursor:
            self.get_one(cursor, "SELECT department_id FROM Departments WHERE department_id=?", department_id)
            row = cursor.execute(
                "SELECT budget_id FROM Budgets WITH (UPDLOCK,HOLDLOCK) WHERE department_id=? AND budget_month=?",
                department_id, month
            ).fetchone()
            if row:
                record_id = row[0]
                if amount < self.total_spent(cursor, record_id):
                    raise BudgetExceededError("Budget cannot be lower than the amount already spent.")
                cursor.execute("UPDATE Budgets SET amount=? WHERE budget_id=?", amount, record_id)
            else:
                record_id = self.insert(cursor, "Budgets", "budget_id",
                                        "department_id,budget_month,amount", department_id, month, amount)
        budget.budget_id = record_id
        self.audit("SET_BUDGET", record_id, department_id=department_id, month=str(month), amount=str(amount))
        return record_id

    def log_usage(self, event):
        user_id = self.positive_int(event.user_id, "User ID")
        model_id = self.positive_int(event.model_id, "Model ID")
        prompt_id = self.positive_int(event.prompt_id, "Prompt ID")
        tokens = self.positive_int(event.tokens, "Tokens")
        event_date = self.parse_date(event.event_date)
        month = event_date.replace(day=1)
        violation_id = None
        with self.transaction() as cursor:
            department_id = self.get_one(cursor, "SELECT department_id FROM Users WHERE user_id=?", user_id)[0]
            model = self.get_one(cursor, "SELECT price_per_1000,approved FROM AIModels WHERE model_id=?", model_id)
            if not model[1]:
                raise ModelNotApprovedError("Only approved AI models may be used.")
            prompt = self.get_one(cursor, "SELECT status FROM PromptTemplates WITH (HOLDLOCK) WHERE prompt_id=?", prompt_id)
            if prompt[0] != "Approved":
                raise PromptNotApprovedError("Only approved prompt templates may be used.")
            budget = cursor.execute(
                "SELECT budget_id,amount FROM Budgets WITH (UPDLOCK,HOLDLOCK) WHERE department_id=? AND budget_month=?",
                department_id, month
            ).fetchone()
            if budget is None:
                raise BudgetExceededError("Set a monthly departmental budget before logging usage.")
            budget_id, amount = budget[0], Decimal(str(budget[1]))
            spent = self.total_spent(cursor, budget_id)
            cost = self.calculate_cost(tokens, model[0])
            if spent >= amount or spent + cost > amount:
                raise BudgetExceededError("Monthly department budget exhausted or insufficient.")
            record_id = self.insert(cursor, "UsageEvents", "usage_id",
                                    "user_id,model_id,prompt_id,budget_id,tokens,event_date,cost",
                                    user_id, model_id, prompt_id, budget_id, tokens, event_date, cost)
            if tokens > self.max_tokens:
                violation_id = self.insert_violation(cursor, Violation(
                    usage_id=record_id, violation_type="Token Limit",
                    description=f"Call exceeds {self.max_tokens} tokens."
                ))
            percentage = (spent + cost) * Decimal(100) / amount
        event.usage_id = record_id
        event.budget_id = budget_id
        event.cost = cost
        self.audit("LOG_USAGE", record_id, user_id=user_id, cost=str(cost),
                   tokens=tokens, budget_id=budget_id, violation_id=violation_id)
        return {"usage_id": record_id, "cost": cost, "budget_percent": percentage,
                "warning": percentage >= 80, "violation_id": violation_id}

    def insert_violation(self, cursor, violation):
        usage_id = self.positive_int(violation.usage_id, "Usage ID")
        kind = self.required(violation.violation_type, "Violation type", 100)
        description = self.required(violation.description, "Description", 500)
        self.get_one(cursor, "SELECT usage_id FROM UsageEvents WHERE usage_id=?", usage_id)
        return self.insert(cursor, "Violations", "violation_id",
                           "usage_id,violation_type,description,status", usage_id, kind, description, "Open")

    def flag_usage(self, violation):
        with self.transaction() as cursor:
            record_id = self.insert_violation(cursor, violation)
        violation.violation_id = record_id
        self.audit("FLAG_USAGE", record_id, usage_id=violation.usage_id, type=violation.violation_type)
        return record_id

    def resolve_violation(self, violation_id, reviewer_id, note):
        violation_id = self.positive_int(violation_id, "Violation ID")
        reviewer_id = self.positive_int(reviewer_id, "Reviewer ID")
        if not str(note or "").strip():
            raise ResolutionRequiredError("A resolution note is required.")
        note = self.required(note, "Resolution note", 500)
        with self.transaction() as cursor:
            status = self.get_one(cursor, "SELECT status FROM Violations WITH (UPDLOCK,HOLDLOCK) WHERE violation_id=?", violation_id)[0]
            if status != "Open":
                raise InvalidStatusError("Violation has already been resolved.")
            role = self.get_one(cursor, "SELECT role FROM Users WHERE user_id=?", reviewer_id)[0]
            if role not in {"Reviewer", "AI Governance Admin"}:
                raise InvalidInputError("Only a reviewer or governance admin may resolve violations.")
            cursor.execute("UPDATE Violations SET status=?, reviewer_id=?, resolution_note=? WHERE violation_id=?",
                           "Resolved", reviewer_id, note, violation_id)
        self.audit("RESOLVE_VIOLATION", violation_id, reviewer_id=reviewer_id, resolution_note=note)

    def query(self, sql, *params):
        with self.transaction() as cursor:
            return [tuple(row) for row in cursor.execute(sql, *params).fetchall()]

    def list_records(self, kind):
        if kind not in self.tables:
            raise InvalidInputError("Unknown record category.")
        return self.query(f"SELECT * FROM {self.tables[kind]}")

    def cost_report(self):
        return self.query("SELECT department,budget_month,budget,total_cost FROM vw_department_monthly_cost ORDER BY department,budget_month")

    def prompt_report(self):
        return self.query(
            "SELECT p.prompt_id,p.title,COUNT(u.usage_id) AS usage_count "
            "FROM PromptTemplates p LEFT JOIN UsageEvents u ON p.prompt_id=u.prompt_id "
            "GROUP BY p.prompt_id,p.title ORDER BY usage_count DESC,p.prompt_id"
        )

    def violation_report(self):
        return self.query(
            "SELECT violation_type,COUNT(*) AS violation_count FROM Violations "
            "GROUP BY violation_type ORDER BY violation_count DESC,violation_type"
        )
