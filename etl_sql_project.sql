
-- Step 1: Create and use database
CREATE DATABASE IF NOT EXISTS online_retail;
USE online_retail;

-- Step 2: Create raw data table
CREATE TABLE raw_data (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description TEXT,
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice DECIMAL(10,2),
    CustomerID VARCHAR(20),
    Country VARCHAR(50)
);

-- Step 3: Load CSV data (adjust path accordingly)
-- LOAD DATA INFILE '/path/to/ETL_Pipeline_Dataset.csv'
-- INTO TABLE raw_data
-- FIELDS TERMINATED BY ',' 
-- ENCLOSED BY '"' 
-- LINES TERMINATED BY '\n' 
-- IGNORE 1 ROWS;

-- Step 4: Cleaned data table
CREATE TABLE cleaned_data AS
SELECT 
    InvoiceNo,
    StockCode,
    Description,
    Quantity,
    InvoiceDate,
    UnitPrice,
    CustomerID,
    Country,
    (Quantity * UnitPrice) AS Revenue
FROM raw_data
WHERE 
    InvoiceNo IS NOT NULL
    AND Quantity > 0
    AND UnitPrice > 0
    AND CustomerID IS NOT NULL;

-- Step 5: Date dimension
CREATE TABLE dim_date AS
SELECT DISTINCT
    DATE(InvoiceDate) AS InvoiceDate,
    DAY(InvoiceDate) AS Day,
    MONTH(InvoiceDate) AS Month,
    YEAR(InvoiceDate) AS Year,
    WEEK(InvoiceDate) AS Week,
    DAYNAME(InvoiceDate) AS DayName
FROM cleaned_data;

-- Step 6: Customer dimension
CREATE TABLE dim_customer AS
SELECT DISTINCT
    CustomerID,
    Country
FROM cleaned_data;

-- Step 7: Revenue by country
CREATE TABLE revenue_by_country AS
SELECT 
    Country, 
    ROUND(SUM(Revenue), 2) AS TotalRevenue
FROM cleaned_data
GROUP BY Country
ORDER BY TotalRevenue DESC;

-- Step 8: Top 10 products
CREATE TABLE top_products AS
SELECT 
    Description,
    SUM(Quantity) AS TotalSold
FROM cleaned_data
GROUP BY Description
ORDER BY TotalSold DESC
LIMIT 10;

-- Step 9: Daily revenue
CREATE TABLE daily_revenue AS
SELECT 
    DATE(InvoiceDate) AS Day,
    ROUND(SUM(Revenue), 2) AS DailyRevenue
FROM cleaned_data
GROUP BY Day
ORDER BY Day;
