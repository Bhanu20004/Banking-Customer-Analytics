-- =====================================================
-- Banking Customer Analytics - Data Cleaning Queries
-- =====================================================

-- View raw data
SELECT *
FROM banking_data;

-- Check total records
SELECT COUNT(*) AS total_records
FROM banking_data;

-- Check for missing values
SELECT
    SUM(CASE WHEN CreditScore IS NULL THEN 1 ELSE 0 END) AS missing_credit_score,
    SUM(CASE WHEN Geography IS NULL THEN 1 ELSE 0 END) AS missing_geography,
    SUM(CASE WHEN Gender IS NULL THEN 1 ELSE 0 END) AS missing_gender,
    SUM(CASE WHEN Age IS NULL THEN 1 ELSE 0 END) AS missing_age,
    SUM(CASE WHEN Balance IS NULL THEN 1 ELSE 0 END) AS missing_balance,
    SUM(CASE WHEN EstimatedSalary IS NULL THEN 1 ELSE 0 END) AS missing_salary,
    SUM(CASE WHEN Exited IS NULL THEN 1 ELSE 0 END) AS missing_exited
FROM banking_data;

-- Check duplicate Customer IDs
SELECT CustomerId, COUNT(*) AS duplicate_count
FROM banking_data
GROUP BY CustomerId
HAVING COUNT(*) > 1;

-- Validate Gender values
SELECT DISTINCT Gender
FROM banking_data;

-- Validate Geography values
SELECT DISTINCT Geography
FROM banking_data;

-- Validate Churn values
SELECT DISTINCT Exited
FROM banking_data;

-- Check Age range
SELECT
    MIN(Age) AS minimum_age,
    MAX(Age) AS maximum_age
FROM banking_data;

-- Check Credit Score range
SELECT
    MIN(CreditScore) AS minimum_credit_score,
    MAX(CreditScore) AS maximum_credit_score
FROM banking_data;

-- Check Account Balance range
SELECT
    MIN(Balance) AS minimum_balance,
    MAX(Balance) AS maximum_balance
FROM banking_data;

-- Check Estimated Salary range
SELECT
    MIN(EstimatedSalary) AS minimum_salary,
    MAX(EstimatedSalary) AS maximum_salary
FROM banking_data;

-- Remove unnecessary columns (example)
SELECT
    CreditScore,
    Geography,
    Gender,
    Age,
    Tenure,
    Balance,
    NumOfProducts,
    HasCrCard,
    IsActiveMember,
    EstimatedSalary,
    Exited
FROM banking_data;
