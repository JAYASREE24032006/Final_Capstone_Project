USE GenGuardDB;
GO

SELECT department, budget_month, budget, total_cost
FROM vw_department_monthly_cost
ORDER BY department, budget_month;

SELECT p.prompt_id, p.title, COUNT(u.usage_id) AS usage_count
FROM PromptTemplates p
LEFT JOIN UsageEvents u ON p.prompt_id = u.prompt_id
GROUP BY p.prompt_id, p.title
ORDER BY usage_count DESC, p.prompt_id;

SELECT violation_type, COUNT(*) AS violation_count
FROM Violations
GROUP BY violation_type
ORDER BY violation_count DESC, violation_type;
