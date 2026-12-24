-- Import data/retail_sales.csv into a table named retail_sales.
-- 1. Overall KPIs
SELECT COUNT(DISTINCT order_id) AS total_orders,
       COUNT(DISTINCT customer_id) AS unique_customers,
       ROUND(SUM(revenue),2) AS total_revenue,
       ROUND(SUM(profit),2) AS total_profit,
       ROUND(AVG(revenue),2) AS average_order_value
FROM retail_sales;

-- 2. Monthly revenue and profit (SQLite)
SELECT strftime('%Y-%m',order_date) AS month,
       ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(profit),2) AS profit
FROM retail_sales GROUP BY strftime('%Y-%m',order_date) ORDER BY month;

-- 3. Category performance
SELECT category,SUM(quantity) AS units_sold,ROUND(SUM(revenue),2) AS revenue,
       ROUND(SUM(profit),2) AS profit
FROM retail_sales GROUP BY category ORDER BY revenue DESC;

-- 4. Top products
SELECT product,SUM(quantity) AS units_sold,ROUND(SUM(revenue),2) AS revenue
FROM retail_sales GROUP BY product ORDER BY revenue DESC LIMIT 10;

-- 5. Customer segment contribution
SELECT customer_segment,COUNT(DISTINCT customer_id) AS customers,ROUND(SUM(revenue),2) AS revenue
FROM retail_sales GROUP BY customer_segment ORDER BY revenue DESC;

-- 6. City-wise sales
SELECT city,COUNT(DISTINCT order_id) AS orders,ROUND(SUM(revenue),2) AS revenue
FROM retail_sales GROUP BY city ORDER BY revenue DESC;
