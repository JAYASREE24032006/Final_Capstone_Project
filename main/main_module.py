from datetime import datetime, time, timedelta, timezone

from dao.genai_service import GenAIService
from entity import Department, User, AIModel, PromptTemplate, Tag, Budget, UsageEvent, Violation
from exception.errors import GenGuardError, InvalidInputError
from util.db_connection import DBConnection
from util.mongo_connection import MongoConnection


class MainModule:
    def __init__(self, service):
        self.service = service

    @staticmethod
    def show(rows):
        if not rows:
            print("No records found.")
        for row in rows:
            print(" | ".join(str(value) for value in row))

    def register_department(self):
        record_id = self.service.register_department(Department(name=input("Department name: ")))
        print("Department registered. ID:", record_id)

    def register_user(self):
        print("Roles: Employee / Prompt Author / Reviewer / AI Governance Admin")
        user = User(name=input("Name: "), email=input("Email: "),
                    department_id=input("Department ID: "), role=input("Role: "))
        print("User registered. ID:", self.service.register_user(user))

    def register_model(self):
        name = input("Model name: ")
        price = input("Price per 1000 tokens: ")
        approved = input("Approved (yes/no): ").strip().lower()
        if approved not in ("yes", "no"):
            raise InvalidInputError("Enter yes or no.")
        model = AIModel(name=name, price_per_1000=price, approved=approved == "yes")
        print("Model registered. ID:", self.service.register_model(model))

    def create_prompt(self):
        prompt = PromptTemplate(title=input("Title: "), content=input("Content: "),
                                author_id=input("Author user ID: "))
        print("Prompt created in Draft. ID:", self.service.create_prompt(prompt))

    def edit_prompt(self):
        self.service.update_prompt(input("Prompt ID: "), input("New title: "), input("New content: "))
        print("Prompt updated.")

    def change_status(self):
        print("Draft -> InReview -> Approved -> Retired")
        self.service.change_prompt_status(input("Prompt ID: "), input("New status: ").strip())
        print("Prompt status updated.")

    def add_tag(self):
        print("Tag added. ID:", self.service.add_tag(Tag(name=input("Tag name: "))))

    def assign_tag(self):
        self.service.tag_prompt(input("Prompt ID: "), input("Tag ID: "))
        print("Tag assigned.")

    def set_budget(self):
        budget = Budget(department_id=input("Department ID: "),
                        budget_month=input("Month first date (YYYY-MM-01): "),
                        amount=input("Budget amount: "))
        print("Budget saved. ID:", self.service.set_budget(budget))

    def log_usage(self):
        event = UsageEvent(user_id=input("User ID: "), model_id=input("Model ID: "),
                           prompt_id=input("Prompt ID: "), tokens=input("Tokens: "),
                           event_date=input("Usage date (YYYY-MM-DD): "))
        result = self.service.log_usage(event)
        print("Usage logged. ID:", result["usage_id"])
        print("Cost:", result["cost"])
        print(f"Budget used: {result['budget_percent']:.2f}%")
        if result["warning"]:
            print("WARNING: Department has used at least 80% of its monthly budget.")
        if result["violation_id"]:
            print("Token limit violation flagged. ID:", result["violation_id"])

    def flag_usage(self):
        violation = Violation(usage_id=input("Usage ID: "),
                              violation_type=input("Violation type: "),
                              description=input("Description: "))
        print("Violation flagged. ID:", self.service.flag_usage(violation))

    def resolve_violation(self):
        self.service.resolve_violation(input("Violation ID: "), input("Reviewer user ID: "),
                                       input("Resolution note: "))
        print("Violation resolved.")

    def list_records(self):
        print("Categories:", ", ".join(self.service.tables))
        kind = input("Category: ").strip().lower()
        self.show(self.service.list_records(kind))

    def cost_report(self):
        print("Department | Month | Budget | Total cost")
        self.show(self.service.cost_report())

    def prompt_report(self):
        print("Prompt ID | Title | Usage count")
        self.show(self.service.prompt_report())

    def violation_report(self):
        print("Violation type | Count")
        self.show(self.service.violation_report())

    def activity_log(self):
        print("1. All logs   2. By record ID   3. By date range")
        choice = input("Filter: ")
        if choice == "1":
            logs = self.service.activity.find()
        elif choice == "2":
            record_id = self.service.positive_int(input("Record ID: "), "Record ID")
            logs = self.service.activity.find(record_id=record_id)
        elif choice == "3":
            start = self.service.parse_date(input("Start date (UTC YYYY-MM-DD): "))
            end = self.service.parse_date(input("End date (UTC YYYY-MM-DD): "))
            if end < start:
                raise InvalidInputError("End date must not be before start date.")
            start = datetime.combine(start, time.min, tzinfo=timezone.utc)
            end = datetime.combine(end + timedelta(days=1), time.min, tzinfo=timezone.utc)
            logs = self.service.activity.find(start=start, end=end)
        else:
            raise InvalidInputError("Choose 1, 2 or 3.")
        if not logs:
            print("No activity found.")
        for log in logs:
            print(log)
        print("Activity counts by operation:")
        for item in self.service.activity.counts():
            print(item["_id"], ":", item["count"])

    def run(self):
        choices = {
            "1": ("Register department", self.register_department),
            "2": ("Register user", self.register_user),
            "3": ("Register AI model", self.register_model),
            "4": ("Create prompt", self.create_prompt),
            "5": ("Edit Draft prompt", self.edit_prompt),
            "6": ("Change prompt status", self.change_status),
            "7": ("Add tag", self.add_tag),
            "8": ("Assign tag to prompt", self.assign_tag),
            "9": ("Set monthly budget", self.set_budget),
            "10": ("Log AI usage", self.log_usage),
            "11": ("Flag policy violation", self.flag_usage),
            "12": ("Resolve violation", self.resolve_violation),
            "13": ("View records", self.list_records),
            "14": ("Cost per department per month", self.cost_report),
            "15": ("Most used prompts", self.prompt_report),
            "16": ("Violations by type", self.violation_report),
            "17": ("MongoDB activity log", self.activity_log)
        }
        while True:
            print("\n=== GenGuard - AI Governance Hub ===")
            for key, (label, _) in choices.items():
                print(f"{key}. {label}")
            print("0. Exit")
            try:
                choice = input("Enter choice: ").strip()
                if choice == "0":
                    print("Thank you for using GenGuard.")
                    break
                if choice in choices:
                    choices[choice][1]()
                else:
                    print("Invalid choice.")
            except (EOFError, KeyboardInterrupt):
                print("\nExiting GenGuard.")
                break
            except (GenGuardError, ValueError) as error:
                print("Error:", error)
            except Exception as error:
                print("Operation failed:", error)

    @staticmethod
    def main():
        try:
            actor = input("Enter operator name: ")
            service = GenAIService(actor)
            print("Connected to SQL Server and MongoDB.")
            MainModule(service).run()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting GenGuard.")
        except Exception as error:
            print("Unable to start the application:", error)
            print("Check config/config.ini and database services.")
        finally:
            DBConnection.close_connection()
            MongoConnection.close_connection()


if __name__ == "__main__":
    MainModule.main()
