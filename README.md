# GenGuard – GenAI Usage Governance and Prompt Library Hub

### Hexaware Final Capstone Project | Python Track

**Developed by:** Jayasree R

![Python](https://img.shields.io/badge/Python-3.13-0078B8?style=flat)
![SQL Server](https://img.shields.io/badge/Database-SQL%20Server-CC2927?style=flat)
![MongoDB](https://img.shields.io/badge/NoSQL-MongoDB-47A248?style=flat)
![Testing](https://img.shields.io/badge/Testing-Pytest-75A832?style=flat)
![Agile](https://img.shields.io/badge/Agile-Scrum-8A2BE2?style=flat)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat&logo=github&logoColor=white)](https://github.com/JAYASREE24032006/Final_Capstone_Project)
[![Jira Project](https://img.shields.io/badge/Jira-Project-0052CC?style=flat&logo=jira&logoColor=white)](https://jayasree2403206.atlassian.net/jira/software/projects/GG/summary)

---

## 1. Project Overview

GenGuard is a console-based GenAI Usage Governance and Prompt Library Hub developed using Python, Microsoft SQL Server and MongoDB as part of the Hexaware Final Capstone Project.

The application provides a centralized platform for managing organizational departments, users, AI models, reusable prompt templates, monthly budgets, AI usage records and policy violations.

GenGuard tracks the number of tokens consumed, calculates the corresponding usage cost, checks model and prompt approval, prevents excessive budget consumption and maintains an activity log.

The project demonstrates relational database design, object-oriented programming, Python collections, abstraction, exception handling, database connectivity, SQL transactions, NoSQL operations and automated unit testing.

The application records and governs simulated AI usage events. It does not directly call an AI model or generate AI responses.

---

## 2. Problem Statement

Organizations are increasingly using generative AI tools across different departments. Without a centralized governance system, it becomes difficult to monitor AI usage, manage expenses, ensure that approved AI models are used and encourage the reuse of approved prompt templates.

Uncontrolled usage may lead to excessive costs, unapproved model usage, inconsistent prompt quality and policy violations.

GenGuard addresses these challenges through a centralized database-backed console application that monitors usage, controls departmental budgets, manages prompt approvals and enables the review of policy violations.

---

## 3. Project Objectives

- Centralize organizational departments, user records and AI model information.
- Maintain a reusable prompt library.
- Manage prompt approval through a defined lifecycle.
- Monitor AI usage through token-based usage records.
- Calculate usage cost using decimal arithmetic.
- Maintain monthly budgets for every department.
- Provide warnings when budget utilization reaches 80%.
- Prevent usage that exceeds the remaining budget.
- Identify and resolve policy violations.
- Generate departmental cost, prompt usage and violation reports.
- Maintain activity logs using MongoDB.
- Handle invalid operations using custom exceptions.
- Verify business rules through automated tests.
- Organize development through three Agile sprints.

---

## 4. Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.13 | Application development (specified training version) |
| Microsoft SQL Server | Relational database management |
| SQL Server Management Studio (SSMS) | Execute SQL scripts and inspect relational data |
| T-SQL | Database creation, constraints, transactions and reports |
| ODBC Driver 18 for SQL Server | SQL Server connection driver |
| pyodbc | Python connectivity to SQL Server |
| MongoDB Community Server | NoSQL activity log storage |
| pymongo | Python connectivity to MongoDB |
| MongoDB Compass | Optional graphical tool to inspect documents |
| OOP | Entity modelling and reusable code |
| ABC | Abstract service interface |
| ConfigParser | Database and policy configuration |
| Decimal | Accurate usage cost and budget calculations |
| Unittest and Pytest | Automated testing |
| Unittest Mock | Simulating MongoDB operations and dependencies |
| Coverage | Measuring code coverage |
| Jira | Agile project management |
| Git and GitHub | Version control and source management |
| VS Code | Development environment |

---

## 5. Application Architecture

GenGuard follows a layered architecture that separates console interaction, business rules, data access, database configuration and testing.

```text
                    User / Operator
                           |
                   Console MainModule
                           |
                      IGenAIService
                           |
                       GenAIService
                  /         |          \
            Entities    Validation   ActivityLog
                         Exceptions       |
                           |          MongoConnection
                      DBConnection        |
                           |           MongoDB
                        SQL Server    (Audit documents)
                    (Business records)
```

### Architecture Layers

| Layer | Responsibility |
| --- | --- |
| Entity | Represents the domain objects using Python classes |
| DAO | Defines service contracts, business rules and database operations |
| Exception | Contains custom application exceptions |
| Util | Reads configuration and manages database connections |
| Main | Provides menu-driven console interaction |
| Tests | Verifies functionality and business rules |
| SQL | Contains table creation, sample data and reporting scripts |
| Docs | Contains ER diagram, test results and Jira planning |
| Jira_Operation | Separate Jira reporting folder to be added for submission |

---

## 6. Project Structure

```text
GenGuard/
├── config/
│   └── config.ini
├── entity/
│   ├── __init__.py
│   ├── department.py
│   ├── user.py
│   ├── ai_model.py
│   ├── prompt_template.py
│   ├── tag.py
│   ├── budget.py
│   ├── usage_event.py
│   └── violation.py
├── dao/
│   ├── __init__.py
│   ├── interfaces.py
│   ├── genai_service.py
│   └── activity_log.py
├── exception/
│   ├── __init__.py
│   └── errors.py
├── util/
│   ├── __init__.py
│   ├── property_util.py
│   ├── db_connection.py
│   └── mongo_connection.py
├── main/
│   ├── __init__.py
│   └── main_module.py
├── sql/
│   ├── 01_tables.sql
│   ├── 02_sample_data.sql
│   └── 03_reports.sql
├── tests/
│   ├── __init__.py
│   └── test_genguard.py
├── docs/
│   ├── er_diagram.png
│   ├── er_diagram.dot
│   ├── JIRA_GUIDE.md
│   ├── jira_backlog.csv
│   └── test_results.txt
├── Jira_Operation/ (separate submission folder)
├── .gitignore
├── requirements.txt
└── README.md
```

The main application is intentionally console-based and does not require a web server, frontend, AI API key or model installation.

---

## 7. Database Design

**SQL Server database:** `GenGuardDB`

The relational database contains eight main business entities and one junction table. The schema also contains a monthly departmental cost view.

| Table | Primary Key | Purpose |
| --- | --- | --- |
| Departments | department_id | Organizational departments |
| Users | user_id | User profiles, departments and roles |
| AIModels | model_id | Registered AI models, prices and approval flags |
| PromptTemplates | prompt_id | Reusable prompt templates and approval status |
| Tags | tag_id | Prompt classification and organization |
| PromptTags | prompt_id, tag_id | Many-to-many association between prompts and tags |
| Budgets | budget_id | Monthly departmental spending limits |
| UsageEvents | usage_id | AI usage, token count and calculated cost |
| Violations | violation_id | Policy issues, reviewer and resolution notes |

### Entity Relationship Diagram

![GenGuard ER Diagram](docs/er_diagram.png)

*PK = Primary Key, FK = Foreign Key, UQ = Unique.*

### Database Relationships

| Parent Table | Child Table | Foreign Key | Relationship |
| --- | --- | --- | --- |
| Departments | Users | department_id | One-to-many |
| Departments | Budgets | department_id | One-to-many |
| Users | PromptTemplates | author_id | One-to-many |
| Users | UsageEvents | user_id | One-to-many |
| AIModels | UsageEvents | model_id | One-to-many |
| PromptTemplates | UsageEvents | prompt_id | One-to-many |
| Budgets | UsageEvents | budget_id | One-to-many |
| UsageEvents | Violations | usage_id | One-to-many |
| Users | Violations | reviewer_id | Optional reviewer; one-to-many |
| PromptTemplates | PromptTags | prompt_id | One-to-many |
| Tags | PromptTags | tag_id | One-to-many |

The PromptTags junction table supports many-to-many relationships between PromptTemplates and Tags. Each violation can have zero or one reviewer, while a reviewer can review many violations. Every other foreign key is non-nullable.

### Database Attributes

#### Departments

| Column | Data Type | Constraint |
| --- | --- | --- |
| department_id | INT | Primary Key, IDENTITY |
| name | NVARCHAR(100) | NOT NULL, UNIQUE |

#### Users

| Column | Data Type | Constraint |
| --- | --- | --- |
| user_id | INT | Primary Key, IDENTITY |
| name | NVARCHAR(100) | NOT NULL |
| email | NVARCHAR(150) | NOT NULL, UNIQUE |
| department_id | INT | NOT NULL, Foreign Key |
| role | NVARCHAR(30) | NOT NULL, permitted role values |

#### AIModels

| Column | Data Type | Constraint |
| --- | --- | --- |
| model_id | INT | Primary Key, IDENTITY |
| name | NVARCHAR(100) | NOT NULL, UNIQUE |
| price_per_1000 | DECIMAL(19,6) | NOT NULL, non-negative |
| approved | BIT | NOT NULL |

#### PromptTemplates

| Column | Data Type | Constraint |
| --- | --- | --- |
| prompt_id | INT | Primary Key, IDENTITY |
| title | NVARCHAR(150) | NOT NULL |
| content | NVARCHAR(2000) | NOT NULL |
| author_id | INT | NOT NULL, Foreign Key |
| status | NVARCHAR(20) | NOT NULL, valid lifecycle status |

#### Tags

| Column | Data Type | Constraint |
| --- | --- | --- |
| tag_id | INT | Primary Key, IDENTITY |
| name | NVARCHAR(50) | NOT NULL, UNIQUE |

#### PromptTags

| Column | Data Type | Constraint |
| --- | --- | --- |
| prompt_id | INT | Composite Primary Key, Foreign Key |
| tag_id | INT | Composite Primary Key, Foreign Key |

#### Budgets

| Column | Data Type | Constraint |
| --- | --- | --- |
| budget_id | INT | Primary Key, IDENTITY |
| department_id | INT | NOT NULL, Foreign Key |
| budget_month | DATE | NOT NULL, first day of month |
| amount | DECIMAL(28,9) | NOT NULL, greater than zero |

A UNIQUE constraint on (department_id, budget_month) ensures one budget per department per month.

#### UsageEvents

| Column | Data Type | Constraint |
| --- | --- | --- |
| usage_id | INT | Primary Key, IDENTITY |
| user_id | INT | NOT NULL, Foreign Key |
| model_id | INT | NOT NULL, Foreign Key |
| prompt_id | INT | NOT NULL, Foreign Key |
| budget_id | INT | NOT NULL, Foreign Key |
| tokens | INT | NOT NULL, greater than zero |
| event_date | DATE | NOT NULL |
| cost | DECIMAL(28,9) | NOT NULL, non-negative |

#### Violations

| Column | Data Type | Constraint |
| --- | --- | --- |
| violation_id | INT | Primary Key, IDENTITY |
| usage_id | INT | NOT NULL, Foreign Key |
| violation_type | NVARCHAR(100) | NOT NULL |
| description | NVARCHAR(500) | NOT NULL |
| status | NVARCHAR(20) | NOT NULL, Open or Resolved |
| reviewer_id | INT | Nullable Foreign Key |
| resolution_note | NVARCHAR(500) | Nullable; required when resolved |

The resolution CHECK constraint requires a reviewer and resolution note for resolved violations.

### Sample Data

| Table | Sample Records |
| --- | ---: |
| Departments | 5 |
| Users | 5 |
| AIModels | 5 |
| PromptTemplates | 5 |
| Tags | 5 |
| PromptTags | 6 |
| Budgets | 5 |
| UsageEvents | 15 |
| Violations | 5 |
| **Total** | **56** |

---

## 8. Functional Modules

### Department and User Management (FR1)

- Register departments.
- Register users with a department and role.
- Retrieve registered department and user records.
- Validate department references, user names and email values.
- Reject duplicate department names and user email addresses.

### AI Model Management (FR1)

- Register AI models.
- Store model price per 1,000 tokens.
- Record model approval status.
- Retrieve registered model details.
- Prevent unapproved models from being used.

### Prompt Library Management (FR2)

- Create reusable prompt templates in Draft status.
- Edit Draft prompts.
- Move prompts through the approval lifecycle.
- Organize prompts using tags.
- Assign multiple tags to a prompt without duplicate links.
- Prevent unapproved or retired prompts from being used.

```text
Draft → InReview → Approved → Retired
```

### AI Usage Tracking (FR3)

- Record user ID, model ID, prompt ID, token count and event date.
- Validate model and prompt approval.
- Calculate usage cost automatically.
- Associate usage with the user's departmental monthly budget.
- Store successful usage events in SQL Server.

### Budget Management (FR4)

- Set a monthly budget for each department.
- Update an existing monthly budget.
- Calculate total spending and budget utilization.
- Warn when utilization reaches or exceeds 80%.
- Block usage beyond the remaining budget.
- Prevent budget reduction below spending already recorded.

### Policy Violation Management (FR5)

- Manually flag recorded usage.
- Automatically flag usage exceeding the configured token threshold.
- Maintain Open and Resolved violation states.
- Record reviewer details and resolution notes.
- Require a Reviewer or AI Governance Admin user ID to resolve a violation.

### User Roles

| Role | Intended Responsibility |
| --- | --- |
| Employee | Record approved AI usage |
| Prompt Author | Prepare and maintain prompt templates |
| Reviewer | Review and resolve policy violations |
| AI Governance Admin | Manage models, budgets and governance settings |

The console uses a trusted operator model rather than authenticated user accounts. Role validation is enforced when resolving a violation; comprehensive role-based access control is a future enhancement.

---

## 9. Object-Oriented Programming

### Encapsulation

The eight entity classes store attributes using private-style fields and expose them through property getters and setters. The service layer performs business-rule validation before writing to the database.

### Abstraction

`IGenAIService` uses the Python ABC module to define the methods required for application functionality.

### Inheritance

`GenAIService` inherits from the abstract `IGenAIService` interface. Custom application exceptions inherit from the shared `GenGuardError` base class.

### Polymorphism

A caller can work through the abstract service contract while the concrete implementation provides database operations. Test fixtures and mock activity-log objects can be substituted for real database dependencies.

### Composition and Dependency Injection

`GenAIService` uses entity objects, a SQL connection and an ActivityLog instance. Test connections and log implementations can be injected to verify behavior without requiring live database services.

---

## 10. Business Rules and Validation

| Rule | Description |
| --- | --- |
| BR1 | AI usage requires an approved AI model |
| BR2 | AI usage requires an approved prompt template |
| BR3 | A valid monthly departmental budget is required; warn at 80% and block usage exceeding the budget |
| BR4 | A violation cannot be resolved without a meaningful resolution note and an eligible reviewer |
| Prompt lifecycle | Draft → InReview → Approved → Retired |
| Prompt editing | Only Draft prompts can be edited |
| Token count | Must be a positive integer within the SQL INT range |
| Model price | Must be non-negative with valid decimal precision |
| Monthly budget | Must be positive and assigned to the first day of a month |
| Budget revision | Cannot be lower than the existing cost total |
| Token policy | Counts above the configured 10,000-token threshold flag a violation |
| Database integrity | Primary keys, unique constraints and valid foreign keys are enforced |

### Cost Calculation

```text
Usage Cost = (Tokens Used × Price per 1,000 Tokens) / 1,000
Budget Utilization (%) = (Total Monthly Cost / Monthly Budget) × 100
Remaining Budget = Monthly Budget − Total Monthly Cost
```

Example:

| Input | Value |
| --- | ---: |
| Tokens used | 1,500 |
| Price per 1,000 tokens | 2 |
| Usage cost | 3 currency units |

The application uses Python Decimal and SQL Server DECIMAL rather than floating-point money arithmetic. It assumes a single unspecified currency.

---

## 11. Service Interface and Implementation

| File | Class | Responsibility |
| --- | --- | --- |
| dao/interfaces.py | IGenAIService | Defines abstract service methods |
| dao/genai_service.py | GenAIService | Implements business rules, SQL queries and transactions |
| dao/activity_log.py | ActivityLog | Implements MongoDB insert, search and aggregation |

### Service Operations

| Function | Purpose |
| --- | --- |
| register_department() | Insert a department |
| register_user() | Insert a user |
| register_model() | Insert an AI model |
| create_prompt() | Create a Draft prompt |
| update_prompt() | Edit Draft prompt content |
| change_prompt_status() | Validate and change prompt status |
| add_tag() | Insert a new tag |
| tag_prompt() | Link a tag with a prompt |
| set_budget() | Create or update a monthly budget |
| log_usage() | Validate and record AI usage |
| flag_usage() | Create a policy violation |
| resolve_violation() | Resolve an existing violation |
| list_records() | Read records from supported table categories |
| cost_report() | Display monthly departmental costs |
| prompt_report() | Display prompt usage counts |
| violation_report() | Display counts of violations by type |

The implementation supports the operations required by the case study, including creation, reading and relevant updates. General deletion is not exposed through the console, preserving the history of usage and audit records.

Parameterized SQL queries are used for input values, and the table-listing operation uses an allowlist of table names.

---

## 12. Report Generation

The application provides three required SQL reports.

| Report | Description |
| --- | --- |
| R1 – Cost per Department per Month | Displays department, budget month, budget and recorded cost |
| R2 – Most Used Prompt Templates | Ranks prompt templates by usage count |
| R3 – Violations by Type | Groups violations by category and counts the records |

The view `vw_department_monthly_cost` calculates total monthly cost per departmental budget.

SQL JOIN, LEFT JOIN, GROUP BY, COUNT, SUM, COALESCE and ORDER BY are used to prepare the reports. The LEFT JOIN operations retain budgets and prompts with no associated usage records.

### Expected Sample Report – Monthly Cost

| Department | Monthly Budget | Total Cost |
| --- | ---: | ---: |
| Engineering | 100 | 9 |
| Finance | 100 | 8 |
| HR | 100 | 7 |
| Marketing | 100 | 7 |
| Support | 100 | 9 |

### Expected Sample Report – Prompt Usage

| Prompt | Usage Count |
| --- | ---: |
| Summarize Text | 7 |
| Draft Email | 5 |
| Code Review | 3 |
| HR Assistant | 0 |
| Old FAQ | 0 |

### Expected Sample Report – Violations

| Type | Count |
| --- | ---: |
| Policy Review | 2 |
| Sensitive Data | 2 |
| Other | 1 |

The values above are based on the original supplied seed data. Reports change as new operations are performed.

---

## 13. Python Collections and Advanced Programming

Python collections and control flow are used to organize application data and simplify execution.

| Concept | Application |
| --- | --- |
| Dictionary | Stores console menu options, prompt transitions, table names and usage-result details |
| Set | Maintains allowed roles and reviewer-role membership |
| List | Stores query results and MongoDB log documents |
| Tuple | Represents SQL query result rows |
| For loop | Displays records, menu options and activity counts |
| While loop | Maintains console execution until Exit is selected |
| Conditional statements | Validate inputs, approval status, budget limits and menu selection |
| Context manager | Controls SQL transaction commit, rollback and cursor cleanup |
| Decimal | Calculates precise usage cost |
| Datetime | Handles usage dates, monthly budgets and UTC activity timestamps |

### Transaction Management

GenGuard checks the available monthly budget and inserts usage within a SQL transaction. SQL Server row locks are used during the budget check to reduce competing updates and prevent overspending.

When a token-limit violation is generated automatically, the usage event and violation are inserted in the same SQL transaction. If either write fails, both are rolled back.

---

## 14. Exception Handling

| Custom Exception | Purpose |
| --- | --- |
| GenGuardError | Base application exception |
| RecordNotFoundError | Handles missing database records |
| InvalidInputError | Handles invalid or duplicate input values |
| ModelNotApprovedError | Rejects an unapproved model |
| PromptNotApprovedError | Rejects an unapproved prompt |
| BudgetExceededError | Handles missing, exhausted or insufficient budget |
| ResolutionRequiredError | Rejects a missing resolution note |
| InvalidStatusError | Rejects invalid prompt or violation status operations |
| ActivityLogError | Reports a MongoDB logging failure after a SQL commit |

The console handles business exceptions and displays messages. Invalid operations roll back their SQL transaction where applicable.

---

## 15. MongoDB Activity Log and Database Connectivity

### MongoDB Activity Log

**Database:** GenGuardDB  
**Collection:** activity_log

MongoDB stores documents representing successful state-changing operations.

| Field | Description |
| --- | --- |
| _id | MongoDB-generated document identifier |
| operation | Operation performed |
| record_id | Identifier of the related SQL record |
| actor | Operator name entered in the console |
| timestamp | UTC timestamp |
| details | Operation-specific information |

Example document (illustrative):

```json
{
  "operation": "LOG_USAGE",
  "record_id": 16,
  "actor": "Jayasree",
  "timestamp": "2026-12-21T05:00:00Z",
  "details": {
    "user_id": 1,
    "cost": "3.000000000",
    "tokens": 1500,
    "budget_id": 1,
    "violation_id": null
  }
}
```

MongoDB supports inserting logs, retrieving all logs, filtering by record ID, filtering by date range and aggregating counts by operation type.

The timestamp is stored as a BSON datetime; the JSON representation above is for explanation. The SQL sample inserts and read-only reports are not audited. Record IDs are local to each SQL table.

### Connectivity Utilities

| Utility | Responsibility |
| --- | --- |
| PropertyUtil | Reads config.ini and prepares the SQL Server connection string |
| DBConnection | Opens and closes the pyodbc SQL Server connection |
| MongoConnection | Opens and pings the MongoDB server, then closes the client on exit |

SQL Server maintains relational business records. MongoDB maintains activity history separately. SQL and MongoDB writes are not a distributed transaction; if MongoDB fails after SQL commits, the application warns the operator not to repeat the operation.

---

## 16. Installation and Setup

### Prerequisites

- Python 3.13
- Microsoft SQL Server Express or Developer Edition
- SQL Server Management Studio (SSMS)
- Microsoft ODBC Driver 18 for SQL Server
- MongoDB Community Server
- MongoDB Compass (optional)
- VS Code
- Git (for cloning the repository)

### Step 1: Open the Project

Download and extract the supplied GenGuard project ZIP. Alternatively, after all project source files have been uploaded, clone the GitHub repository:

```powershell
git clone https://github.com/JAYASREE24032006/Final_Capstone_Project.git
cd Final_Capstone_Project
```

Open the folder containing requirements.txt and the main, sql and config directories in VS Code.

### Step 2: Create a Virtual Environment

```powershell
python --version
python -m venv .venv
```

Activate the environment in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` directly in place of `python` in the commands below.

### Step 3: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

Alternatively:

```powershell
python -m pip install pyodbc pymongo pytest coverage
```

### Step 4: Set Up SQL Server

1. Open SQL Server Management Studio.
2. Connect to the installed SQL Server instance using Windows Authentication.
3. For a default local Express named instance, use `localhost\SQLEXPRESS` if that is the actual instance installed.
4. Open the SQL scripts from the sql folder.
5. Execute them in the following order:

```text
01_tables.sql
02_sample_data.sql
03_reports.sql
```

Run the table-creation and seed scripts once against a new database. The scripts expect a fresh set of tables; do not execute the seed script repeatedly.

Verify the database:

```sql
USE GenGuardDB;
GO

SELECT name FROM sys.tables;
SELECT * FROM Departments;
SELECT * FROM Users;
SELECT * FROM UsageEvents;
SELECT * FROM vw_department_monthly_cost;
```

### Step 5: Configure Database Credentials

Open `config/config.ini`.

Example for the local SQL Server Express named instance and Windows Authentication:

```ini
[database]
hostname=localhost\SQLEXPRESS
port=
database=GenGuardDB
username=
password=
driver=ODBC Driver 18 for SQL Server
trusted_connection=yes

[mongodb]
uri=mongodb://localhost:27017/
database=GenGuardDB

[policy]
max_tokens_per_call=10000
```

Use the exact server name shown in SSMS. For a default instance listening on a fixed TCP port, specify the hostname and actual port (for example, localhost and 1433). If SQL Authentication is used, set trusted_connection=no and provide the appropriate SQL login credentials.

The supplied connection helper trusts the local SQL Server certificate for this training setup. Production deployment requires appropriate certificate validation and secured database configuration. Never publish real passwords or secrets in GitHub.

### Step 6: Set Up MongoDB

1. Open Windows Services using `services.msc`.
2. Confirm that the MongoDB Server service is running.
3. Start MongoDB Compass if you want to inspect documents.
4. Connect using:

```text
mongodb://localhost:27017/
```

The GenGuardDB database and activity_log collection are created automatically on the first successful business activity. Manual collection creation is not required.

Both SQL Server and MongoDB services must be running for the actual console application. SSMS and Compass do not need to remain open.

### Step 7: Run the Application

Execute the following command from the project root:

```powershell
python -m main.main_module
```

Enter your operator name, for example:

```text
Enter operator name: Jayasree
```

The application connects to both databases and displays the main menu.

---

## 17. Application Workflow

```text
Start GenGuard
      |
Enter operator name
      |
Connect to SQL Server and MongoDB
      |
Display main menu
      |
Select operation
      |
Validate input and business rules
      |
Execute SQL query / transaction
      |
Write MongoDB activity log for successful changes
      |
Display result or error message
      |
Return to menu or exit
```

### Console Menu

| Choice | Operation |
| ---: | --- |
| 1 | Register department |
| 2 | Register user |
| 3 | Register AI model |
| 4 | Create prompt |
| 5 | Edit Draft prompt |
| 6 | Change prompt status |
| 7 | Add tag |
| 8 | Assign tag to prompt |
| 9 | Set monthly budget |
| 10 | Log AI usage |
| 11 | Flag policy violation |
| 12 | Resolve violation |
| 13 | View records |
| 14 | Cost per department per month |
| 15 | Most used prompts |
| 16 | Violations by type |
| 17 | MongoDB activity log |
| 0 | Exit |

### Demonstration Scenarios

The following demonstrations assume the unchanged December 2026 sample data.

**Scenario A1 – Budget Warning and Blocking**

1. Select option 9. For department 1, set the budget for 2026-12-01 to 15.
2. Select option 10. Enter user 1, model 1, prompt 1, 1500 tokens and date 2026-12-10.
3. The usage costs 3. With existing spending of 9, the total becomes 12 (80%), producing a warning.
4. Repeat the same usage to reach 15 (100%).
5. Attempt another usage event; the application rejects it.
6. Select option 14 to inspect the report.

**Scenario A2 – Prompt and Model Approval**

1. Restore department 1's budget to 100 through option 9.
2. Select option 10 with user 1, model 1, prompt 4, 1000 tokens and date 2026-12-10. Prompt 4 is Draft and the request is rejected.
3. Use option 6 to move prompt 4 to InReview, then Approved.
4. Retry the usage request; it should now be accepted if sufficient budget remains.
5. Try using model 5, which is not approved; it is rejected.

**Scenario A3 – Violation Handling and Activity Log**

1. Log 11000 tokens using an approved model and prompt with sufficient budget.
2. Find the newly generated token-limit violation through option 13.
3. Select option 12, enter the violation ID and reviewer ID 3, and try leaving the note blank.
4. Retry with a meaningful resolution note.
5. Select option 17 to inspect activity logs and operation counts.
6. Refresh the activity_log collection in MongoDB Compass to view stored documents.

---

## 18. Unit Testing

Automated testing verifies the application's business rules, validations, transaction behavior, reports and MongoDB logging operations.

Tests are consolidated into `tests/test_genguard.py`.

### Testing Areas

| Test Area | Description |
| --- | --- |
| Entity testing | Verify properties and stored values |
| Master data testing | Verify department, user and model registration |
| Model approval | Accept approved models and reject unapproved models |
| Prompt approval | Reject Draft and Retired prompts |
| Lifecycle | Verify valid and invalid state transitions |
| Budget | Verify warnings, limits and missing budget behavior |
| Cost calculation | Verify exact decimal calculations |
| Violation | Verify flagging, resolution note and reviewer restrictions |
| Reports | Verify aggregate SQL report values |
| Input validation | Verify invalid token counts, dates, prices and missing records |
| Transactions | Verify rollback behavior |
| MongoDB logs | Verify document structure, filtering and counts |
| Console | Verify invalid choices and exit behavior |

### Execute Tests

```powershell
python -m unittest discover -s tests -v
```

Or:

```powershell
python -m pytest -v
```

### Execute Tests with Coverage

```powershell
python -m coverage run -m unittest discover -s tests
python -m coverage report -m
```

To generate a local HTML coverage report:

```powershell
python -m coverage html
```

Open htmlcov/index.html after successful execution.

### Recorded Test Results

| Result | Count |
| --- | ---: |
| Tests executed | 37 |
| Passed | 37 |
| Failed | 0 |
| Skipped | 0 |

The supplied tests passed in the Python 3.12 development environment, and all 37 tests passed again with unittest during documentation verification. They use an in-memory SQL fixture adapted from the project scripts and mocked MongoDB operations. The test fixture is not the production database.

The live application uses SQL Server and MongoDB, and its complete live integration and Python 3.13 compatibility must be verified on the target machine. No coverage percentage is claimed until coverage is actually run.

See the supplied [recorded test results](docs/test_results.txt).

---

## 19. Agile Project Management

GenGuard follows Agile Scrum planning through three incremental development sprints. Jira organizes epics, stories, priorities, planned sprint dates and story point estimates.

### Jira Project Information

| Field | Details |
| --- | --- |
| Project Name | GenGuard |
| Project Key | GG |
| Methodology | Agile Scrum |
| Project Type | Team-managed software project |
| Planned Sprints | 3 |
| Epics | 3 |
| User Stories | 16 |
| Total Work Items | 19 |
| Story Points | 56 |
| Priorities | High and Medium |
| Developer | Jayasree R |
| Planned Project Period | 10 November – 21 December 2026 |

[Open GenGuard Jira Project](https://jayasree2403206.atlassian.net/jira/software/projects/GG/summary)

The case study specifies three sprints across ten working days. The dates below are the calendar windows configured for this project in Jira, rather than the original ten-day example schedule.

---

## 20. Sprint Planning

| Sprint | Planned Duration | Focus Area | Stories | Points |
| --- | --- | --- | ---: | ---: |
| Sprint 1 | 10–20 Nov 2026 | Database & Domain | 5 | 16 |
| Sprint 2 | 23 Nov–8 Dec 2026 | Business Logic & Data Access | 7 | 25 |
| Sprint 3 | 9–21 Dec 2026 | Application & Delivery | 4 | 15 |
| **Total** | **10 Nov–21 Dec 2026** | **GenGuard Development** | **16** | **56** |

---

## 21. Epic and User Story Details

| Epic Key | Epic Name | Story Keys |
| --- | --- | --- |
| GG-1 | Database & Domain | GG-4 to GG-8 |
| GG-2 | Business Logic & Data Access | GG-9 to GG-15 |
| GG-3 | Application & Delivery | GG-16 to GG-19 |

### Epic 1 – Database & Domain

As a developer, I want a normalized database and clear Python domain classes so that the application maintains reliable and consistent data.

### Epic 2 – Business Logic & Data Access

As an AI governance administrator, I want a validated service layer so that AI usage is approved, spending is controlled and policy violations are tracked.

### Epic 3 – Application & Delivery

As an evaluator, I want a working console interface, tested business rules and clear documentation so that I can verify the capstone requirements.

---

## 22. Sprint 1 – Database & Domain

**Duration:** 10 November – 20 November 2026

**Sprint Goal:** Design the relational database, prepare sample data and model the application entities.

| Story ID | User Story | Points | Priority |
| --- | --- | ---: | --- |
| GG-4 | Create layered project and Git repository | 2 | High |
| GG-5 | Design ER diagram and relational tables | 3 | High |
| GG-6 | Create SQL schema and sample data | 5 | High |
| GG-7 | Write three SQL reports and monthly cost view | 3 | Medium |
| GG-8 | Create eight entity classes with properties | 3 | Medium |
| **Total** | | **16** | |

### Deliverables

- GenGuardDB relational database schema.
- Nine SQL tables and database constraints.
- Sample business data.
- ER diagram and table relationships.
- Three SQL reports and monthly cost view.
- Eight Python entity classes.
- Layered repository structure.

---

## 23. Sprint 2 – Business Logic & Data Access

**Duration:** 23 November – 8 December 2026

**Sprint Goal:** Implement core governance features, database connectivity, business policies and activity logging.

| Story ID | User Story | Points | Priority |
| --- | --- | ---: | --- |
| GG-9 | Configure SQL Server and MongoDB connectivity | 3 | High |
| GG-10 | Implement service interface and custom exceptions | 3 | High |
| GG-11 | Register departments, users and models | 3 | High |
| GG-12 | Manage prompts lifecycle and tags | 5 | High |
| GG-13 | Implement budget and usage calculation with approvals | 5 | High |
| GG-14 | Implement violation handling and SQL transaction | 3 | High |
| GG-15 | Implement MongoDB logs and aggregation | 3 | High |
| **Total** | | **25** | |

### Deliverables

- SQL Server and MongoDB connection utilities.
- Abstract service contract and concrete service implementation.
- User and model registration.
- Prompt library, approval lifecycle and tags.
- Budget management and token-based cost calculation.
- Policy validation, exceptions and transaction management.
- MongoDB audit logs and aggregation.

---

## 24. Sprint 3 – Application & Delivery

**Duration:** 9 December – 21 December 2026

**Sprint Goal:** Integrate the console application, test the business rules and prepare the final submission.

| Story ID | User Story | Points | Priority |
| --- | --- | ---: | --- |
| GG-16 | Build console menu and validation | 5 | High |
| GG-17 | Test business rules, reports and exceptions | 5 | High |
| GG-18 | Verify databases and demo scenarios on local machine | 3 | High |
| GG-19 | Complete README and submission evidence | 2 | Medium |
| **Total** | | **15** | |

### Deliverables

- Menu-driven console application.
- Automated tests and recorded test output.
- Database demonstration and reporting scenarios.
- Project README and ER diagram.
- Jira planning and reporting files.
- GitHub submission.

---

## 25. Jira Operations and Reporting

The separate `Jira_Operation/` submission folder contains CSV reports generated from the actual connected GenGuard Jira project.

```text
Jira_Operation/
├── work-item-details.csv
├── work-item-creation-trend.csv
├── work-item-completion-trend.csv
├── work-item-lead-time.csv
├── work-item-cycle-time.csv
├── work-items-by-assignee.csv
├── work-items-by-status.csv
├── work-items-by-type.csv
├── work-items-by-priority.csv
├── sprint-details.csv
├── sprint-progress.csv
├── epic-summary.csv
└── README.md
```

Extract the separately supplied Jira operations ZIP and copy its Jira_Operation folder into the source repository root.

### Jira Snapshot

As of the export on 21 December 2026, the Jira project contained three epics and 16 stories with 56 estimated story points. All 19 work items were recorded as To Do and unassigned; all three sprints were in the future/not-started state. Actual issue records were created on 20 December 2026. Planned sprint dates are distinguished from actual issue creation and completion dates. The CSV reports leave unavailable completion, lead and cycle times blank.

These CSV files are reports reconstructed from retrieved Jira data, not native Jira chart downloads.

### Project Evidence

The original project includes the ER diagram and recorded automated-test output. For the final submission, capture genuine screenshots of:

- SQL Server tables and report output in SSMS.
- Successful console execution, budget warnings and denied usage.
- MongoDB activity documents in Compass.
- Unit test and coverage results.
- Actual Jira sprint/backlog and summary views.

Add the screenshots to the docs folder and link their actual filenames here after capturing them.

---

## 26. Definition of Ready

A work item is ready for development when:

- The requirement is clearly described.
- Acceptance criteria and business rules are available.
- Dependencies are identified.
- Priority and story points are assigned.
- The item is organized into an appropriate sprint.
- The required development environment is available.

---

## 27. Definition of Done

A work item can be marked complete when:

- The required functionality is implemented.
- Input validation and business rules are verified.
- Relevant automated tests pass.
- Required live database scenarios are verified.
- SQL transactions and exception handling are validated.
- Documentation and submission evidence are updated.
- Changes are reviewed and committed to GitHub.
- Jira status is updated to reflect the actual work performed.

---

## 28. Sprint Ceremonies

| Ceremony | Purpose |
| --- | --- |
| Sprint Planning | Select stories, define sprint goals and estimate work |
| Daily Scrum | Discuss progress and identify blockers |
| Sprint Review | Demonstrate completed functionality |
| Sprint Retrospective | Identify improvements for later development |
| Backlog Refinement | Review requirements, priorities and estimates |

These ceremonies describe the planned Agile process, not independently verified attendance records.

---

## 29. Key Learning Outcomes

- Normalized relational database design.
- Primary keys, foreign keys, unique constraints and junction tables.
- SQL Server database connectivity using pyodbc.
- Python object-oriented programming and abstract interfaces.
- Dictionaries, lists, sets, tuples, loops and control flow.
- Decimal calculations and date handling.
- Business rule validation and custom exception handling.
- SQL queries, transactions, locking and rollback.
- MongoDB document management and aggregation.
- Automated testing with unittest and mocking.
- Agile Scrum, Jira story planning and GitHub version control.

---

## 30. Future Enhancements

- Web-based AI governance dashboard.
- User authentication and role-based access control.
- External AI model/API integration.
- Automated model and prompt approval workflows.
- Departmental budget notifications.
- Advanced analytics and usage visualization.
- CSV, PDF and Excel report exports.
- REST API integration.
- Cloud-hosted SQL Server and MongoDB.
- Reliable cross-database audit delivery and production-grade security.

---

## 31. Conclusion

GenGuard provides a centralized approach to enterprise AI usage governance using Python, Microsoft SQL Server and MongoDB. The application brings together AI model registration, prompt approval, usage monitoring, departmental budgets, cost reporting and policy violation management within a structured console-based system.

The project demonstrates the practical application of relational and NoSQL database design, object-oriented principles, Python collections, business rules, database connectivity, transaction management, exception handling and automated testing.

The three-sprint Agile development plan organizes the project from database design and domain modelling through service implementation, testing and final delivery.

### Scope and Assumptions

- GenGuard governs recorded AI usage; it does not call a real AI model.
- The application assumes a trusted console operator; the operator name is not authentication.
- The token threshold is a configurable additional demonstration policy.
- Blocked usage requests do not create usage events.
- SQL Server and MongoDB operations are separate; the project does not implement distributed transactions.
- AI assistance (ChatGPT) was used for the initial project implementation, testing scenarios and documentation. The developer should review and understand the code before submission.

---

## 32. Author

**Jayasree R**  
Hexaware Final Capstone Project  
Python Track

**GenGuard – GenAI Usage Governance and Prompt Library Hub**

Developed as part of the Hexaware Final Capstone Project.

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat&logo=github&logoColor=white)](https://github.com/JAYASREE24032006/Final_Capstone_Project)
[![Jira Project](https://img.shields.io/badge/Jira-Project-0052CC?style=flat&logo=jira&logoColor=white)](https://jayasree2403206.atlassian.net/jira/software/projects/GG/summary)
