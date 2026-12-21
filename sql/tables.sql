IF DB_ID('GenGuardDB') IS NULL
    EXEC ('CREATE DATABASE GenGuardDB');
GO
USE GenGuardDB;
GO

CREATE TABLE Departments (
    department_id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Users (
    user_id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(100) NOT NULL,
    email NVARCHAR(150) NOT NULL UNIQUE,
    department_id INT NOT NULL REFERENCES Departments(department_id),
    role NVARCHAR(30) NOT NULL CHECK (role IN ('Employee','Prompt Author','Reviewer','AI Governance Admin'))
);

CREATE TABLE AIModels (
    model_id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(100) NOT NULL UNIQUE,
    price_per_1000 DECIMAL(19,6) NOT NULL CHECK (price_per_1000 >= 0),
    approved BIT NOT NULL
);

CREATE TABLE PromptTemplates (
    prompt_id INT IDENTITY(1,1) PRIMARY KEY,
    title NVARCHAR(150) NOT NULL,
    content NVARCHAR(2000) NOT NULL,
    author_id INT NOT NULL REFERENCES Users(user_id),
    status NVARCHAR(20) NOT NULL CHECK (status IN ('Draft','InReview','Approved','Retired'))
);

CREATE TABLE Tags (
    tag_id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE PromptTags (
    prompt_id INT NOT NULL REFERENCES PromptTemplates(prompt_id),
    tag_id INT NOT NULL REFERENCES Tags(tag_id),
    PRIMARY KEY (prompt_id, tag_id)
);

CREATE TABLE Budgets (
    budget_id INT IDENTITY(1,1) PRIMARY KEY,
    department_id INT NOT NULL REFERENCES Departments(department_id),
    budget_month DATE NOT NULL CHECK (DAY(budget_month) = 1),
    amount DECIMAL(28,9) NOT NULL CHECK (amount > 0),
    UNIQUE (department_id, budget_month)
);

CREATE TABLE UsageEvents (
    usage_id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT NOT NULL REFERENCES Users(user_id),
    model_id INT NOT NULL REFERENCES AIModels(model_id),
    prompt_id INT NOT NULL REFERENCES PromptTemplates(prompt_id),
    budget_id INT NOT NULL REFERENCES Budgets(budget_id),
    tokens INT NOT NULL CHECK (tokens > 0),
    event_date DATE NOT NULL,
    cost DECIMAL(28,9) NOT NULL CHECK (cost >= 0)
);

CREATE TABLE Violations (
    violation_id INT IDENTITY(1,1) PRIMARY KEY,
    usage_id INT NOT NULL REFERENCES UsageEvents(usage_id),
    violation_type NVARCHAR(100) NOT NULL,
    description NVARCHAR(500) NOT NULL,
    status NVARCHAR(20) NOT NULL CHECK (status IN ('Open','Resolved')),
    reviewer_id INT NULL REFERENCES Users(user_id),
    resolution_note NVARCHAR(500) NULL,
    CHECK (status = 'Open' OR (reviewer_id IS NOT NULL AND resolution_note IS NOT NULL))
);
GO

CREATE VIEW vw_department_monthly_cost AS
SELECT d.name AS department, b.budget_month, b.amount AS budget,
       COALESCE(SUM(u.cost), 0) AS total_cost
FROM Departments d
JOIN Budgets b ON d.department_id = b.department_id
LEFT JOIN UsageEvents u ON b.budget_id = u.budget_id
GROUP BY d.name, b.budget_month, b.amount;
GO
