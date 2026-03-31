-- ============================================================
-- SQL Reference Queries for Fabric Data Warehouse (Module 4)
-- ============================================================
-- These queries can be run in the ECommerce_DW warehouse.
-- Copilot may generate similar queries from natural language.
-- ============================================================

-- 1. Top 10 Products by Revenue (Last 30 Days)
SELECT TOP 10
    p.product_name,
    p.category,
    SUM(f.total_revenue) AS total_revenue,
    COUNT(f.order_id)    AS order_count
FROM fact_sales f
JOIN dim_products p ON f.product_id = p.product_id
WHERE f.order_date >= DATEADD(DAY, -30, GETDATE())
GROUP BY p.product_name, p.category
ORDER BY total_revenue DESC;


-- 2. Revenue by Customer Segment per Month
SELECT
    c.customer_segment,
    f.order_year,
    f.order_month,
    SUM(f.total_revenue)        AS monthly_revenue,
    COUNT(DISTINCT f.customer_id) AS unique_customers
FROM fact_sales f
JOIN dim_customers c ON f.customer_id = c.customer_id
GROUP BY c.customer_segment, f.order_year, f.order_month
ORDER BY f.order_year, f.order_month, monthly_revenue DESC;


-- 3. Customer Lifetime Value (Simplified)
SELECT
    c.customer_id,
    c.full_name,
    c.customer_segment,
    COUNT(f.order_id)    AS total_orders,
    SUM(f.total_revenue) AS lifetime_revenue,
    AVG(f.total_amount)  AS avg_order_value,
    MIN(f.order_date)    AS first_order,
    MAX(f.order_date)    AS last_order
FROM dim_customers c
JOIN fact_sales f ON c.customer_id = f.customer_id
GROUP BY c.customer_id, c.full_name, c.customer_segment
ORDER BY lifetime_revenue DESC;


-- 4. Product Performance Ranking by Category
SELECT
    p.product_name,
    p.category,
    p.price_tier,
    SUM(f.total_revenue) AS total_revenue,
    COUNT(f.order_id) AS order_count,
    RANK() OVER (
        PARTITION BY p.category
        ORDER BY SUM(f.total_revenue) DESC
    ) AS category_rank
FROM dim_products p
JOIN fact_sales f ON p.product_id = f.product_id
GROUP BY p.product_name, p.category, p.price_tier;


-- 5. Monthly Revenue Trend
SELECT
    order_year,
    order_month,
    SUM(total_revenue) AS monthly_revenue,
    COUNT(order_id)    AS total_orders
FROM fact_sales
GROUP BY order_year, order_month
ORDER BY order_year, order_month;


-- 6. Top 5 States by Order Volume
SELECT TOP 5
    shipping_state,
    COUNT(order_id)      AS order_count,
    SUM(total_amount)    AS total_revenue,
    AVG(total_amount)    AS avg_order_value
FROM fact_sales
GROUP BY shipping_state
ORDER BY order_count DESC;


-- 7. Payment Method Distribution
SELECT
    payment_method,
    COUNT(order_id)      AS order_count,
    SUM(total_amount)    AS total_revenue,
    AVG(total_amount)    AS avg_order_value,
    CAST(COUNT(order_id) * 100.0 / SUM(COUNT(order_id)) OVER () AS DECIMAL(5,2)) AS pct_of_orders
FROM fact_sales
GROUP BY payment_method
ORDER BY order_count DESC;


-- 8. Sales Summary View
CREATE VIEW vw_sales_summary AS
SELECT
    c.customer_segment,
    p.category        AS product_category,
    f.order_year,
    f.order_month,
    SUM(f.total_revenue)          AS total_revenue,
    COUNT(f.order_id)             AS order_count,
    COUNT(DISTINCT f.customer_id) AS unique_customers,
    AVG(f.total_amount)           AS avg_order_value
FROM fact_sales f
JOIN dim_customers c ON f.customer_id = c.customer_id
JOIN dim_products p  ON f.product_id  = p.product_id
GROUP BY
    c.customer_segment,
    p.category,
    f.order_year,
    f.order_month;
