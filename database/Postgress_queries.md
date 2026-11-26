
-- ==========================================
-- 1. CREATING THE USERS TABLE
-- ==========================================

-- Create a table called users.
-- ID is automatically generated and serves as the primary key.
-- Email must be unique and cannot be NULL.
-- Active defaults to TRUE if no value is provided.

CREATE TABLE users (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    address TEXT,
    username TEXT,
    active BOOLEAN NOT NULL DEFAULT TRUE
);


-- ==========================================
-- 2. RETRIEVING DATA (SELECT)
-- ==========================================

-- Retrieve all columns and records from users.

SELECT * FROM users;


-- ==========================================
-- 3. ALTERING TABLES (ALTER TABLE)
-- ==========================================

-- Add an age column to the existing users table.
-- CHECK ensures that age cannot be negative.


ALTER TABLE users ADD COLUMN age INTEGER CHECK (age >= 0);
ALTER TABLE users ADD COLUMN created_at TIMESTAMPTZ NOT NULL DEFAULT now()


-- ==========================================
-- 4. INSERTING DATA (INSERT INTO)
-- ==========================================

-- Insert a single user into the users table.

INSERT INTO users (email, address, username, age)
VALUES ('test@gmail.com', 'high street road', 'johndoe', 35);


-- Insert multiple users using a single INSERT statement.

INSERT INTO users (email, address, username, age) VALUES
('janedoe@gmail.com', 'main street road', 'janedoe', 28),
('michael@gmail.com', 'accra central', 'michael23', 24),
('sarah@gmail.com', 'spintex road', 'sarahj', 31),
('david@gmail.com', 'east legon', 'davidk', 27),
('emily@gmail.com', 'high street road', 'emilyrose', 22),
('kwame@gmail.com', 'tema community 5', 'kwame99', 35),
('ama@gmail.com', 'madina road', 'amaofficial', 29),
('richard@gmail.com', 'osu oxford street', 'richardb', 40),
('grace@gmail.com', 'dansoman road', 'gracek', 26);


-- ==========================================
-- 5. UPDATING RECORDS (UPDATE)
-- ==========================================

-- Update the age of the user whose ID is 1.

UPDATE users
SET age = 40
WHERE id = 1;


-- Set the user's active status to FALSE.
-- Both conditions must match for the record to be updated.

UPDATE users
SET active = FALSE
WHERE id = 5 AND username = 'davidk';


-- ==========================================
-- 6. DELETING RECORDS (DELETE)
-- ==========================================

-- Delete the user whose ID is 1.

DELETE FROM users
WHERE id = 1;


-- ==========================================
-- 7. AGGREGATE FUNCTIONS
-- ==========================================

-- COUNT(*) counts all records.
-- AVG(age) calculates the average age.
-- MIN(age) returns the lowest age.
-- MAX(age) returns the highest age.

SELECT
    COUNT(*),
    AVG(age),
    MIN(age),
    MAX(age)
FROM users;


-- ==========================================
-- 8. TRANSACTIONS
-- ==========================================

-- BEGIN starts a transaction.
-- Changes are not permanently committed yet.

BEGIN;

-- Deactivate the user with ID 4.
UPDATE users
SET active = FALSE
WHERE id = 4;

-- Deactivate the user with ID 6.
UPDATE users
SET active = FALSE
WHERE id = 6;

-- COMMIT permanently saves the transaction changes.
COMMIT;

-- ROLLBACK can be used instead of COMMIT
-- to undo uncommitted changes.





-- ==========================================
-- 9. DELETING A TABLE
-- ==========================================

-- DROP TABLE removes the entire table.
-- CASCADE also removes dependent objects.
-- WARNING: This is destructive.

DROP TABLE users CASCADE;


-- ==========================================
-- 10. CREATING AN EMPLOYEE PROFILE TABLE
-- ==========================================

-- Create an employee_profile table.
-- user_id references the ID column in users.
-- This establishes a FOREIGN KEY relationship.
-- role and department are mandatory.
-- is_active defaults to TRUE.

CREATE TABLE employee_profile (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id INTEGER,
    role TEXT NOT NULL,
    department TEXT NOT NULL,
    created_at DATE,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (user_id) REFERENCES users(id)
);


-- ==========================================
-- 11. RETRIEVING EMPLOYEE PROFILES
-- ==========================================

-- Retrieve all employee profile records.

SELECT * FROM employee_profile;


-- ==========================================
-- 12. INSERTING EMPLOYEE PROFILES
-- ==========================================

-- Insert a single employee profile.

INSERT INTO employee_profile
(user_id, role, department, created_at, is_active)
VALUES
(5, 'Software Developer', 'Engineering', CURRENT_DATE, TRUE);


-- Insert multiple employee profiles.

INSERT INTO employee_profile
(user_id, role, department, created_at, is_active)
VALUES
(1, 'Frontend Developer', 'Engineering', CURRENT_DATE, TRUE),
(2, 'Backend Developer', 'Engineering', CURRENT_DATE, TRUE),
(3, 'UI/UX Designer', 'Design', CURRENT_DATE, TRUE),
(4, 'Human Resource Manager', 'Human Resources', CURRENT_DATE, TRUE),
(6, 'Data Analyst', 'Data Science', CURRENT_DATE, TRUE),
(7, 'Project Manager', 'Operations', CURRENT_DATE, TRUE),
(8, 'Marketing Specialist', 'Marketing', CURRENT_DATE, FALSE),
(9, 'Accountant', 'Finance', CURRENT_DATE, TRUE),
(10, 'IT Support Specialist', 'IT', CURRENT_DATE, TRUE);


-- ==========================================
-- 13. ADDING A NEW COLUMN
-- ==========================================

-- Add a rate column to employee_profile.
-- Existing records will initially have NULL values.

ALTER TABLE employee_profile
ADD COLUMN rate INTEGER;


-- ==========================================
-- 14. INNER JOIN
-- ==========================================

-- INNER JOIN returns records with matching user IDs
-- in both users and employee_profile.

SELECT u.username, e.role
FROM users u
INNER JOIN employee_profile e
ON e.user_id = u.id;


-- ==========================================
-- 15. LEFT JOIN
-- ==========================================

-- LEFT JOIN returns ALL records from users.
-- Matching employee profile records are included.
-- Users without employee profiles will have NULL values
-- for the employee_profile columns.

SELECT u.username, e.rate
FROM users u
LEFT JOIN employee_profile e
ON e.user_id = u.id;


-- ==========================================
-- 16. RIGHT JOIN
-- ==========================================

-- RIGHT JOIN returns ALL records from employee_profile.
-- Matching user records are included.
-- Employee profiles without matching users will have
-- NULL values for the users columns.

SELECT u.username, e.is_active, e.rate
FROM users u
RIGHT JOIN employee_profile e
ON e.user_id = u.id;


-- ==========================================
-- JSONB
-- ==========================================

CREATE TABLE IF NOT EXISTS employee_details ( 
			id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            user_id INTEGER REFERENCES users(id),
            extra_data JSONB NOT NULL,
            created_at TIMESTAMPTZ DEFAULT NOW()
        )

SELECT * FROM employee_details;


-- ==========================================
-- Operator	Meaning
->	Get a field (result stays JSON)
->>	Get a field as text
@>	Contains
?	Has this key
-- ==========================================

SELECT extra_data -> 'skills'
FROM employee_details;

SELECT extra_data ->> 'skills'
FROM employee_details;

SELECT *
FROM employee_details
WHERE extra_data ->> 'remote' = 'true';


SELECT *
FROM employee_details
WHERE extra_data -> 'skills' ? 'Python';
