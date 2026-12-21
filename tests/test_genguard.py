import re
import sqlite3
import unittest
from datetime import date, datetime, timezone
from decimal import Decimal
from pathlib import Path
from unittest.mock import Mock, patch

from dao.activity_log import ActivityLog
from dao.genai_service import GenAIService
from entity import AIModel, Budget, Department, PromptTemplate, Tag, UsageEvent, User, Violation
from exception.errors import (
    ActivityLogError, BudgetExceededError, InvalidInputError, InvalidStatusError,
    ModelNotApprovedError, PromptNotApprovedError, RecordNotFoundError, ResolutionRequiredError
)
from main.main_module import MainModule


SQL = Path(__file__).resolve().parent.parent / "sql"


class LocalCursor:
    def __init__(self, cursor):
        self.cursor = cursor

    def execute(self, query, *params):
        query = re.sub(r" WITH \([A-Z,]+\)", "", query)
        match = re.search(r" OUTPUT INSERTED\.(\w+)", query)
        if match:
            query = query.replace(match.group(0), "") + " RETURNING " + match.group(1)
        params = tuple(str(value) if isinstance(value, (Decimal, date)) else value for value in params)
        self.cursor.execute(query, params)
        return self

    def fetchone(self):
        return self.cursor.fetchone()

    def fetchall(self):
        return self.cursor.fetchall()

    def close(self):
        self.cursor.close()


class LocalConnection:
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("PRAGMA foreign_keys = ON")
        self.db.create_function("DAY", 1, lambda value: date.fromisoformat(value).day)
        schema = (SQL / "01_tables.sql").read_text()
        schema = schema[schema.index("CREATE TABLE Departments"):]
        schema = re.sub(r"INT IDENTITY\(1,1\) PRIMARY KEY", "INTEGER PRIMARY KEY AUTOINCREMENT", schema)
        schema = re.sub(r"^GO\s*$", "", schema, flags=re.M)
        self.db.executescript(schema)
        seed = (SQL / "02_sample_data.sql").read_text().split("GO", 1)[1]
        self.db.executescript(seed)

    def cursor(self):
        return LocalCursor(self.db.cursor())

    def commit(self):
        self.db.commit()

    def rollback(self):
        self.db.rollback()

    def close(self):
        self.db.close()


class GenGuardTests(unittest.TestCase):
    def setUp(self):
        self.connection = LocalConnection()
        self.activity = Mock()
        self.service = GenAIService("Test Operator", self.connection, self.activity)
        self.day = date(2026, 12, 10)

    def tearDown(self):
        self.connection.close()

    def usage(self, model=1, prompt=1, tokens=1000, user=1):
        return UsageEvent(user_id=user, model_id=model, prompt_id=prompt,
                          tokens=tokens, event_date=self.day)

    def budget(self, amount):
        return self.service.set_budget(Budget(department_id=1, budget_month=date(2026, 12, 1), amount=amount))

    def test_entity_properties(self):
        department = Department()
        department.name = "AI Lab"
        self.assertEqual(department.name, "AI Lab")

    def test_register_department(self):
        record_id = self.service.register_department(Department(name="AI Lab"))
        self.assertEqual(record_id, 6)
        self.activity.log.assert_called_once()

    def test_register_user(self):
        user = User(name="New User", email="new@example.com", department_id=1, role="Employee")
        self.assertEqual(self.service.register_user(user), 6)

    def test_register_model(self):
        model = AIModel(name="New Model", price_per_1000="0.123456", approved=True)
        self.assertEqual(self.service.register_model(model), 6)

    def test_approved_model_allowed(self):
        result = self.service.log_usage(self.usage())
        self.assertEqual(result["cost"], Decimal("2.000000000"))
        self.activity.log.assert_called_once()

    def test_unapproved_model_rejected(self):
        with self.assertRaises(ModelNotApprovedError):
            self.service.log_usage(self.usage(model=5))
        self.activity.log.assert_not_called()

    def test_approved_prompt_allowed(self):
        self.assertEqual(self.service.log_usage(self.usage(prompt=3))["usage_id"], 16)

    def test_draft_prompt_rejected(self):
        with self.assertRaises(PromptNotApprovedError):
            self.service.log_usage(self.usage(prompt=4))

    def test_retired_prompt_rejected(self):
        with self.assertRaises(PromptNotApprovedError):
            self.service.log_usage(self.usage(prompt=5))

    def test_budget_warning_at_80_percent(self):
        self.budget("15")
        result = self.service.log_usage(self.usage(tokens=1500))
        self.assertEqual(result["budget_percent"], Decimal(80))
        self.assertTrue(result["warning"])

    def test_budget_exact_then_blocked(self):
        self.budget("11")
        result = self.service.log_usage(self.usage())
        self.assertEqual(result["budget_percent"], Decimal(100))
        with self.assertRaises(BudgetExceededError):
            self.service.log_usage(self.usage())
        self.assertEqual(len(self.service.list_records("usage")), 16)

    def test_usage_over_budget(self):
        self.budget("10")
        with self.assertRaises(BudgetExceededError):
            self.service.log_usage(self.usage())

    def test_budget_below_existing_spend(self):
        with self.assertRaises(BudgetExceededError):
            self.budget("8")

    def test_missing_budget(self):
        event = self.usage()
        event.event_date = date(2027, 1, 1)
        with self.assertRaises(BudgetExceededError):
            self.service.log_usage(event)

    def test_resolution_with_note(self):
        self.service.resolve_violation(1, 3, "Reviewed and corrected")
        self.assertEqual(self.service.list_records("violations")[0][4], "Resolved")

    def test_resolution_without_note(self):
        with self.assertRaises(ResolutionRequiredError):
            self.service.resolve_violation(1, 3, " ")

    def test_resolution_by_employee_rejected(self):
        with self.assertRaises(InvalidInputError):
            self.service.resolve_violation(1, 1, "Reviewed")

    def test_prompt_lifecycle(self):
        prompt_id = self.service.create_prompt(PromptTemplate(title="New", content="Text", author_id=1))
        self.service.update_prompt(prompt_id, "Updated", "New text")
        for status in ("InReview", "Approved", "Retired"):
            self.service.change_prompt_status(prompt_id, status)
        self.assertEqual(self.service.list_records("prompts")[-1][4], "Retired")

    def test_invalid_lifecycle(self):
        with self.assertRaises(InvalidStatusError):
            self.service.change_prompt_status(4, "Approved")

    def test_cost_calculations(self):
        self.assertEqual(GenAIService.calculate_cost(1000, "1.5"), Decimal("1.5"))
        self.assertEqual(GenAIService.calculate_cost(125, "0.123456"), Decimal("0.015432"))

    def test_cost_report(self):
        result = {row[0]: Decimal(str(row[3])) for row in self.service.cost_report()}
        self.assertEqual(result, {"Engineering": Decimal(9), "Finance": Decimal(8),
                                  "HR": Decimal(7), "Marketing": Decimal(7), "Support": Decimal(9)})

    def test_prompt_report(self):
        result = [(row[0], row[2]) for row in self.service.prompt_report()]
        self.assertEqual(result, [(1, 7), (2, 5), (3, 3), (4, 0), (5, 0)])

    def test_violation_report(self):
        self.assertEqual(self.service.violation_report(), [("Policy Review", 2), ("Sensitive Data", 2), ("Other", 1)])

    def test_missing_user(self):
        with self.assertRaises(RecordNotFoundError):
            self.service.log_usage(self.usage(user=999))

    def test_empty_name(self):
        with self.assertRaises(InvalidInputError):
            self.service.register_department(Department(name=""))

    def test_bad_tokens_and_date(self):
        with self.assertRaises(InvalidInputError):
            self.service.log_usage(self.usage(tokens=-1))
        event = self.usage()
        event.event_date = "2026-02-30"
        with self.assertRaises(InvalidInputError):
            self.service.log_usage(event)

    def test_invalid_price(self):
        with self.assertRaises(InvalidInputError):
            self.service.register_model(AIModel(name="Invalid", price_per_1000="-1"))

    def test_tags_many_to_many(self):
        tag_id = self.service.add_tag(Tag(name="Research"))
        self.service.tag_prompt(1, tag_id)
        self.service.tag_prompt(2, tag_id)
        self.assertIn((1, tag_id), self.service.list_records("prompt_tags"))
        self.assertIn((2, tag_id), self.service.list_records("prompt_tags"))

    def test_duplicate_tag_assignment(self):
        with self.assertRaises(InvalidInputError):
            self.service.tag_prompt(1, 1)

    def test_flag_usage(self):
        record_id = self.service.flag_usage(Violation(usage_id=1, violation_type="Review", description="Check"))
        self.assertEqual(record_id, 6)

    def test_automatic_violation_transaction(self):
        result = self.service.log_usage(self.usage(tokens=11000))
        self.assertEqual(result["violation_id"], 6)
        self.assertEqual(len(self.service.list_records("usage")), 16)
        self.assertEqual(len(self.service.list_records("violations")), 6)

    def test_transaction_rollback(self):
        with patch.object(self.service, "insert_violation", side_effect=RuntimeError("Write failed")):
            with self.assertRaises(RuntimeError):
                self.service.log_usage(self.usage(tokens=11000))
        self.assertEqual(len(self.service.list_records("usage")), 15)
        self.assertEqual(len(self.service.list_records("violations")), 5)
        self.activity.log.assert_not_called()

    def test_audit_failure_message(self):
        self.activity.log.side_effect = RuntimeError("Mongo unavailable")
        with self.assertRaises(ActivityLogError):
            self.service.register_department(Department(name="AI Lab"))
        self.assertEqual(len(self.service.list_records("departments")), 6)

    def test_menu_invalid_choice_then_exit(self):
        with patch("builtins.input", side_effect=["99", "0"]), patch("builtins.print") as output:
            MainModule(self.service).run()
        output.assert_any_call("Invalid choice.")
        output.assert_any_call("Thank you for using GenGuard.")


class MongoActivityTests(unittest.TestCase):
    def setUp(self):
        self.collection = Mock()
        self.log = ActivityLog({"activity_log": self.collection})

    def test_activity_document(self):
        self.log.log("SET_BUDGET", 2, "Admin", {"amount": "100"})
        document = self.collection.insert_one.call_args.args[0]
        self.assertEqual(document["operation"], "SET_BUDGET")
        self.assertEqual(document["record_id"], 2)
        self.assertEqual(document["actor"], "Admin")
        self.assertEqual(document["details"], {"amount": "100"})
        self.assertIsInstance(document["timestamp"], datetime)

    def test_find_by_record_and_date(self):
        self.collection.find.return_value.sort.return_value = []
        start = datetime(2026, 12, 1, tzinfo=timezone.utc)
        end = datetime(2026, 12, 2, tzinfo=timezone.utc)
        self.log.find(record_id=2, start=start, end=end)
        self.collection.find.assert_called_once_with(
            {"record_id": 2, "timestamp": {"$gte": start, "$lt": end}}, {"_id": 0}
        )

    def test_counts(self):
        self.collection.aggregate.return_value = [{"_id": "SET_BUDGET", "count": 2}]
        self.assertEqual(self.log.counts()[0]["count"], 2)
        pipeline = self.collection.aggregate.call_args.args[0]
        self.assertEqual(pipeline[0]["$group"]["_id"], "$operation")


if __name__ == "__main__":
    unittest.main()
