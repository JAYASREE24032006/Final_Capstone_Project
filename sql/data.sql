USE GenGuardDB;
GO

INSERT INTO Departments(name) VALUES
('Engineering'),('Marketing'),('HR'),('Finance'),('Support');

INSERT INTO Users(name,email,department_id,role) VALUES
('Arun','arun@example.com',1,'Employee'),
('Priya','priya@example.com',2,'Prompt Author'),
('Meena','meena@example.com',3,'Reviewer'),
('Kiran','kiran@example.com',4,'AI Governance Admin'),
('Divya','divya@example.com',5,'Employee');

INSERT INTO AIModels(name,price_per_1000,approved) VALUES
('Model A',2.000000,1),
('Model B',1.500000,1),
('Model C',3.000000,1),
('Model D',2.500000,1),
('Experimental Model',4.000000,0);

INSERT INTO PromptTemplates(title,content,author_id,status) VALUES
('Summarize Text','Summarize the supplied text.',2,'Approved'),
('Draft Email','Write a professional email.',2,'Approved'),
('Code Review','Review the supplied code.',1,'Approved'),
('HR Assistant','Summarize HR policy.',3,'Draft'),
('Old FAQ','Answer FAQs.',5,'Retired');

INSERT INTO Tags(name) VALUES
('Summary'),('Email'),('Code'),('HR'),('Support');

INSERT INTO PromptTags(prompt_id,tag_id) VALUES
(1,1),(1,5),(2,2),(3,3),(4,4),(5,5);

INSERT INTO Budgets(department_id,budget_month,amount) VALUES
(1,'2026-12-01',100.00),
(2,'2026-12-01',100.00),
(3,'2026-12-01',100.00),
(4,'2026-12-01',100.00),
(5,'2026-12-01',100.00);

INSERT INTO UsageEvents(user_id,model_id,prompt_id,budget_id,tokens,event_date,cost) VALUES
(1,1,1,1,1000,'2026-12-01',2),
(1,1,3,1,2000,'2026-12-02',4),
(1,2,3,1,2000,'2026-12-03',3),
(2,1,2,2,1000,'2026-12-01',2),
(2,2,2,2,2000,'2026-12-02',3),
(2,1,1,2,1000,'2026-12-03',2),
(3,1,1,3,1000,'2026-12-01',2),
(3,2,1,3,2000,'2026-12-02',3),
(3,1,2,3,1000,'2026-12-03',2),
(4,3,3,4,1000,'2026-12-01',3),
(4,1,1,4,1000,'2026-12-02',2),
(4,2,2,4,2000,'2026-12-03',3),
(5,1,1,5,1000,'2026-12-01',2),
(5,4,2,5,2000,'2026-12-02',5),
(5,1,1,5,1000,'2026-12-03',2);

INSERT INTO Violations(usage_id,violation_type,description,status,reviewer_id,resolution_note) VALUES
(1,'Sensitive Data','Sample content review required.','Open',NULL,NULL),
(4,'Sensitive Data','Sample content flagged.','Resolved',3,'Sensitive data removed.'),
(7,'Policy Review','Usage requires review.','Open',NULL,NULL),
(10,'Policy Review','Usage reviewed.','Resolved',3,'Reviewer verified compliance.'),
(13,'Other','Sample issue.','Open',NULL,NULL);
