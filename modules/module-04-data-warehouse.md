# Module 4 — Analyze Data with Fabric Data Warehouse

| | |
|---|---|
| **Duration** | 30 minutes |
| **Objective** | Use natural language analytics to explore large datasets in Fabric Data Warehouse |
| **Skills** | Data Warehouse creation, SQL analytics, Copilot-generated queries, performance tuning |

---

## Background

The **Fabric Data Warehouse** is a fully managed, enterprise-grade SQL analytics engine. Unlike traditional data warehouses, it stores data natively in **OneLake** using the open Delta/Parquet format. Copilot can write T-SQL queries from plain English questions, enabling analysts to get insights without writing SQL.

---

## Activity 1: Create a Fabric Data Warehouse

### Steps

1. In the workspace, click **+ New item** → **Warehouse**
2. Name it `ECommerce_DW`
3. Wait for the warehouse to provision

### Copilot Prompt (to describe the warehouse)

```
Create a data warehouse optimized for analyzing e-commerce sales and customer behavior.
```

### Expected Copilot Response

Copilot should describe:
- The purpose of the warehouse (centralized analytics)
- Recommended schema design (star schema with fact and dimension tables)
- Key tables to include
- Indexing and distribution guidance

---

## Activity 2: Load Curated Data into the Warehouse

### Option A: Cross-Database Query (Shortcut)

Fabric Data Warehouse can query Lakehouse tables directly via **shortcuts**:

1. In `ECommerce_DW`, click **Get data** → **New shortcut**
2. Select **Microsoft OneLake**
3. Browse to `ecommerce_curated` Lakehouse
4. Add shortcuts for:
   - `dim_customers`
   - `dim_products`
   - `fact_sales`

### Option B: CREATE TABLE AS SELECT (CTAS)

Open a **New SQL query** in the warehouse and run:

```sql
-- Create dimension tables
CREATE TABLE dim_customers AS
SELECT * FROM ecommerce_curated.dbo.dim_customers;

CREATE TABLE dim_products AS
SELECT * FROM ecommerce_curated.dbo.dim_products;

-- Create fact table
CREATE TABLE fact_sales AS
SELECT * FROM ecommerce_curated.dbo.fact_sales;
```

> **Note:** Adjust the cross-database reference path based on your Lakehouse location.

---

## Activity 3: Ask Business Questions with Copilot

Now use Copilot to analyze the data using natural language. Open a **New SQL query** and use the Copilot pane.

### Business Question 1: Top Products

#### Copilot Prompt

```
What are the top 10 products by revenue in the last 30 days?
```

#### Expected Generated SQL (approximate)

```sql
SELECT
    p.product_name,
    p.category,
    SUM(f.total_revenue) AS total_revenue,
    COUNT(f.order_id) AS order_count
FROM fact_sales f
JOIN dim_products p ON f.product_id = p.product_id
WHERE f.order_date >= DATEADD(day, -30, GETDATE())
GROUP BY p.product_name, p.category
ORDER BY total_revenue DESC
OFFSET 0 ROWS FETCH NEXT 10 ROWS ONLY;
```

#### Follow-Up Prompt

```
Explain the SQL query you generated and suggest performance improvements.
```

Copilot should explain:
- The JOIN between fact and dimension tables
- The date filter logic
- The aggregation and sorting
- Suggestions like adding indexes, pre-aggregating in a view, or partitioning by date

---

### Business Question 2: Customer Segmentation Revenue

#### Copilot Prompt

```
Show revenue breakdown by customer segment for each month in 2025.
```

#### Expected Generated SQL

```sql
SELECT
    c.customer_segment,
    f.order_year,
    f.order_month,
    SUM(f.total_revenue) AS monthly_revenue,
    COUNT(DISTINCT f.customer_id) AS unique_customers
FROM fact_sales f
JOIN dim_customers c ON f.customer_id = c.customer_id
WHERE f.order_year = 2025
GROUP BY c.customer_segment, f.order_year, f.order_month
ORDER BY f.order_month, monthly_revenue DESC;
```

---

### Business Question 3: Product Category Trends

#### Copilot Prompt

```
Which product categories are growing fastest? Compare this quarter versus last quarter.
```

---

### Business Question 4: Geographic Analysis

#### Copilot Prompt

```
What are the top 5 states by order volume, and what is the average order value for each?
```

---

### Business Question 5: Payment Method Insights

#### Copilot Prompt

```
Show the distribution of payment methods and the average order value for each.
```

---

## Activity 4: Create Analytical Views with Copilot

### Copilot Prompt

```
Create a SQL view called vw_sales_summary that joins fact_sales with dim_customers and dim_products, and includes customer_segment, product category, order_year, order_month, total_revenue, and order_count.
```

### Expected SQL

```sql
CREATE VIEW vw_sales_summary AS
SELECT
    c.customer_segment,
    p.category AS product_category,
    f.order_year,
    f.order_month,
    SUM(f.total_revenue) AS total_revenue,
    COUNT(f.order_id) AS order_count,
    COUNT(DISTINCT f.customer_id) AS unique_customers,
    AVG(f.total_amount) AS avg_order_value
FROM fact_sales f
JOIN dim_customers c ON f.customer_id = c.customer_id
JOIN dim_products p ON f.product_id = p.product_id
GROUP BY
    c.customer_segment,
    p.category,
    f.order_year,
    f.order_month;
```

---

## Activity 5: Performance Optimization

### Copilot Prompt

```
Analyze the queries I've run and suggest performance optimizations for this warehouse.
```

### Concepts Copilot May Cover

| Optimization | Description |
|---|---|
| **Statistics** | Auto-created; Copilot may suggest updating manually for skewed data |
| **Result set caching** | Fabric caches query results for repeated queries |
| **Materialized views** | Pre-compute expensive aggregations |
| **Column selection** | `SELECT *` → select only needed columns |
| **Predicate pushdown** | Filters applied at storage layer for Delta tables |

---

## SQL Reference Queries

Use these if Copilot-generated queries need adjustment:

### Total Revenue by Month

```sql
SELECT
    order_year,
    order_month,
    SUM(total_revenue) AS monthly_revenue,
    COUNT(order_id) AS total_orders
FROM fact_sales
GROUP BY order_year, order_month
ORDER BY order_year, order_month;
```

### Customer Lifetime Value (Simplified)

```sql
SELECT
    c.customer_id,
    c.full_name,
    c.customer_segment,
    COUNT(f.order_id) AS total_orders,
    SUM(f.total_revenue) AS lifetime_revenue,
    AVG(f.total_amount) AS avg_order_value,
    MIN(f.order_date) AS first_order,
    MAX(f.order_date) AS last_order
FROM dim_customers c
JOIN fact_sales f ON c.customer_id = f.customer_id
GROUP BY c.customer_id, c.full_name, c.customer_segment
ORDER BY lifetime_revenue DESC;
```

### Product Performance Ranking

```sql
SELECT
    p.product_name,
    p.category,
    p.price_tier,
    SUM(f.total_revenue) AS total_revenue,
    COUNT(f.order_id) AS order_count,
    RANK() OVER (PARTITION BY p.category ORDER BY SUM(f.total_revenue) DESC) AS category_rank
FROM dim_products p
JOIN fact_sales f ON p.product_id = f.product_id
GROUP BY p.product_name, p.category, p.price_tier;
```

---

## ✅ Checkpoint

Before proceeding to Module 5, verify:

- [ ] Data Warehouse `ECommerce_DW` exists with data loaded
- [ ] You asked at least 3 business questions using Copilot
- [ ] Copilot generated valid SQL that returned results
- [ ] You created the `vw_sales_summary` view
- [ ] You understand how Copilot translates questions to SQL

---

**Next:** [Module 5 — Real-Time Analytics & Live Data Streams](module-05-realtime-analytics.md)
