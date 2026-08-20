-- =====================================================
-- Banking Customer Analytics - Analysis Queries
-- =====================================================

-- Total Customers
SELECT COUNT(*) AS total_customers
FROM banking_data;

-- Overall Churn Rate
SELECT
    ROUND(AVG(Exited) * 100, 2) AS churn_rate_percentage
FROM banking_data;

-- Customers by Geography
SELECT
    Geography,
    COUNT(*) AS total_customers
FROM banking_data
GROUP BY Geography
ORDER BY total_customers DESC;

-- Customers by Gender
SELECT
    Gender,
    COUNT(*) AS total_customers
FROM banking_data
GROUP BY Gender
ORDER BY total_customers DESC;

-- Average Age
SELECT
    ROUND(AVG(Age), 2) AS average_age
FROM banking_data;

-- Average Credit Score
SELECT
    ROUND(AVG(CreditScore), 2) AS average_credit_score
FROM banking_data;

-- Average Account Balance
SELECT
    ROUND(AVG(Balance), 2) AS average_balance
FROM banking_data;

-- Average Estimated Salary
SELECT
    ROUND(AVG(EstimatedSalary), 2) AS average_salary
FROM banking_data;

-- Product Usage Distribution
SELECT
    NumOfProducts,
    COUNT(*) AS customers
FROM banking_data
GROUP BY NumOfProducts
ORDER BY NumOfProducts;

-- Customer Activity Distribution
SELECT
    IsActiveMember,
    COUNT(*) AS customers
FROM banking_data
GROUP BY IsActiveMember;

-- Credit Card Ownership
SELECT
    HasCrCard,
    COUNT(*) AS customers
FROM banking_data
GROUP BY HasCrCard;

-- Churn by Geography
SELECT
    Geography,
    ROUND(AVG(Exited) * 100, 2) AS churn_rate
FROM banking_data
GROUP BY Geography
ORDER BY churn_rate DESC;

-- Churn by Gender
SELECT
    Gender,
    ROUND(AVG(Exited) * 100, 2) AS churn_rate
FROM banking_data
GROUP BY Gender
ORDER BY churn_rate DESC;

-- Churn by Activity Status
SELECT
    IsActiveMember,
    ROUND(AVG(Exited) * 100, 2) AS churn_rate
FROM banking_data
GROUP BY IsActiveMember;

-- Average Balance by Geography
SELECT
    Geography,
    ROUND(AVG(Balance), 2) AS average_balance
FROM banking_data
GROUP BY Geography
ORDER BY average_balance DESC;

-- Average Credit Score by Geography
SELECT
    Geography,
    ROUND(AVG(CreditScore), 2) AS average_credit_score
FROM banking_data
GROUP BY Geography
ORDER BY average_credit_score DESC;

-- Top 5 Customers with Highest Balance
SELECT
    CustomerId,
    Geography,
    Balance
FROM banking_data
ORDER BY Balance DESC
LIMIT 5;

-- Customers with Zero Balance
SELECT COUNT(*) AS zero_balance_customers
FROM banking_data
WHERE Balance = 0;

-- Active vs Inactive Customers
SELECT
    IsActiveMember,
    COUNT(*) AS total_customers
FROM banking_data
GROUP BY IsActiveMember;

-- Churn by Number of Products
SELECT
    NumOfProducts,
    ROUND(AVG(Exited) * 100, 2) AS churn_rate
FROM banking_data
GROUP BY NumOfProducts
ORDER BY NumOfProducts;