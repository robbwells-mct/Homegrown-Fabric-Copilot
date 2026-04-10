# Copilot Prompt Library — Homegrown Fabric Copilot

This file is a curated, ready-to-use collection of every Copilot prompt embedded in the
[Homegrown-Fabric-Copilot](.) lab. Prompts are organized by module and workload so you
can quickly find, copy, and paste them into the appropriate Microsoft Fabric experience.

> **How to use this file**
> 1. Navigate to the relevant Fabric workload (Pipeline editor, SQL query editor, Notebook, KQL queryset, etc.).
> 2. Open the **Copilot** pane (✨ icon).
> 3. Copy the prompt from the fenced code block below and paste it into Copilot.
> 4. Refine with the follow-up prompts where provided.

---

## Module 01 — Workspace Setup

### 1. Describe the workspace and recommended workloads

```
Explain what this Fabric workspace will be used for and which analytics workloads I should create for an enterprise e-commerce analytics solution.
```

> Source: [`modules/module-01-workspace-setup.md` lines 96–98](modules/module-01-workspace-setup.md)

---

### 2. List specific Fabric items to create

```
What specific Fabric items should I create for data ingestion, transformation, warehousing, real-time monitoring, and machine learning?
```

> Source: [`modules/module-01-workspace-setup.md` lines 118–120](modules/module-01-workspace-setup.md)

---

### 3. Describe the logical architecture

```
Describe the logical architecture for this solution, from raw data to executive dashboards.
```

> Source: [`modules/module-01-workspace-setup.md` lines 122–124](modules/module-01-workspace-setup.md)

---

## Module 02 — Data Ingestion (Data Pipeline)

### 4. Create a data pipeline (high-level)

```
Create a data pipeline that ingests e-commerce order, customer, and product data into OneLake for analytics.
```

> Source: [`modules/module-02-data-ingestion.md` lines 48–50](modules/module-02-data-ingestion.md)

---

### 5. Create a pipeline with four Copy Data activities (detailed)

```
Create a pipeline with four Copy Data activities:
1. Copy customers.csv from Lakehouse files to a delta table called raw_customers
2. Copy products.csv from Lakehouse files to a delta table called raw_products
3. Copy orders.csv from Lakehouse files to a delta table called raw_orders
4. Copy order_items.csv from Lakehouse files to a delta table called raw_order_items
All tables should be stored in the ecommerce_raw Lakehouse.
```

> Source: [`modules/module-02-data-ingestion.md` lines 69–76](modules/module-02-data-ingestion.md)

---

### 6. Explain the pipeline in business terms

```
Explain each step of this pipeline in business terms.
```

> Source: [`modules/module-02-data-ingestion.md` lines 110–112](modules/module-02-data-ingestion.md)

---

### 7. Add a daily schedule

```
Add a daily schedule to this pipeline that runs at 2:00 AM UTC.
```

> Source: [`modules/module-02-data-ingestion.md` lines 128–130](modules/module-02-data-ingestion.md)

---

## Module 03 — Data Transformation (Dataflows Gen2)

### 8. Create a Dataflow Gen2 (high-level)

```
Create a Dataflow Gen2 to clean and transform the e-commerce order data for analytics.
```

> Source: [`modules/module-03-dataflows-gen2.md` lines 28–30](modules/module-03-dataflows-gen2.md)

---

### 9. Transform customer data → `dim_customers`

```
Clean the customer data:
- Remove rows where email is null
- Standardize country names to uppercase
- Add a column called full_name combining first_name and last_name
- Convert signup_date to Date type
- Rename the output to dim_customers
```

> Source: [`modules/module-03-dataflows-gen2.md` lines 62–69](modules/module-03-dataflows-gen2.md)

---

### 10. Transform product data → `dim_products`

```
Clean the product data:
- Ensure unit_price is a decimal number
- Trim whitespace from product_name and category
- Add a column called price_tier: "Budget" if under 25, "Mid-Range" if 25-100, "Premium" if over 100
- Rename the output to dim_products
```

> Source: [`modules/module-03-dataflows-gen2.md` lines 95–100](modules/module-03-dataflows-gen2.md)

---

### 11. Build star-schema fact table → `fact_sales`

```
Join orders with order_items on order_id, then:
- Calculate total_revenue as SUM of line_total per order
- Add a column order_year extracted from order_date
- Add a column order_month extracted from order_date
- Filter to only Completed orders
- Rename the output to fact_sales
```

> Source: [`modules/module-03-dataflows-gen2.md` lines 118–125](modules/module-03-dataflows-gen2.md)

---

### 12. Optimize transformations for analytics performance

```
Optimize this transformation for analytics performance and explain why.
```

> Source: [`modules/module-03-dataflows-gen2.md` lines 143–145](modules/module-03-dataflows-gen2.md)

---

## Module 04 — Data Warehouse (SQL Analytics)

### 13. Describe the warehouse design

```
Create a data warehouse optimized for analyzing e-commerce sales and customer behavior.
```

> Source: [`modules/module-04-data-warehouse.md` lines 27–29](modules/module-04-data-warehouse.md)

---

### 14. Top 10 products by revenue

```
What are the top 10 products by revenue in the last 30 days?
```

> Source: [`modules/module-04-data-warehouse.md` lines 83–85](modules/module-04-data-warehouse.md)

---

### 15. Explain generated SQL and suggest improvements

```
Explain the SQL query you generated and suggest performance improvements.
```

> Source: [`modules/module-04-data-warehouse.md` lines 106–108](modules/module-04-data-warehouse.md)

---

### 16. Revenue breakdown by customer segment per month

```
Show revenue breakdown by customer segment for each month in 2025.
```

> Source: [`modules/module-04-data-warehouse.md` lines 122–124](modules/module-04-data-warehouse.md)

---

### 17. Fastest-growing product categories (quarter over quarter)

```
Which product categories are growing fastest? Compare this quarter versus last quarter.
```

> Source: [`modules/module-04-data-warehouse.md` lines 148–150](modules/module-04-data-warehouse.md)

---

### 18. Top states by order volume and average order value

```
What are the top 5 states by order volume, and what is the average order value for each?
```

> Source: [`modules/module-04-data-warehouse.md` lines 158–160](modules/module-04-data-warehouse.md)

---

### 19. Payment method distribution and average order value

```
Show the distribution of payment methods and the average order value for each.
```

> Source: [`modules/module-04-data-warehouse.md` lines 167–169](modules/module-04-data-warehouse.md)

---

### 20. Create the `vw_sales_summary` analytical view

```
Create a SQL view called vw_sales_summary that joins fact_sales with dim_customers and dim_products, and includes customer_segment, product category, order_year, order_month, total_revenue, and order_count.
```

> Source: [`modules/module-04-data-warehouse.md` lines 177–179](modules/module-04-data-warehouse.md)

---

### 21. Suggest warehouse performance optimizations

```
Analyze the queries I've run and suggest performance optimizations for this warehouse.
```

> Source: [`modules/module-04-data-warehouse.md` lines 210–212](modules/module-04-data-warehouse.md)

---

## Module 05 — Real-Time Analytics (KQL)

### 22. Set up monitoring and detect revenue spikes

```
Set up real-time analytics to monitor live e-commerce order events and detect revenue spikes.
```

> Source: [`modules/module-05-realtime-analytics.md` lines 90–92](modules/module-05-realtime-analytics.md)

---

### 23. Identify unusual sales patterns right now

```
What unusual sales patterns are occurring right now?
```

> Source: [`modules/module-05-realtime-analytics.md` lines 111–113](modules/module-05-realtime-analytics.md)

---

### 24. Top products by sales volume (last 15 minutes)

```
Which products have the highest sales volume in the last 15 minutes?
```

> Source: [`modules/module-05-realtime-analytics.md` lines 132–134](modules/module-05-realtime-analytics.md)

---

### 25. Live orders by state (last hour)

```
Show a breakdown of live orders by state in the last hour.
```

> Source: [`modules/module-05-realtime-analytics.md` lines 151–153](modules/module-05-realtime-analytics.md)

---

## Module 06 — Spark Analytics (Notebooks)

### 26. Load curated tables into Spark DataFrames

```
Load the dim_customers, dim_products, and fact_sales tables from the Lakehouse into Spark DataFrames.
```

> Source: [`modules/module-06-spark-analytics.md` lines 37–39](modules/module-06-spark-analytics.md)

---

### 27. Analyze customer purchasing patterns and trends

```
Use Apache Spark to analyze customer purchasing patterns and identify trends.
```

> Source: [`modules/module-06-spark-analytics.md` lines 63–65](modules/module-06-spark-analytics.md)

---

### 28. Compare behavior across customer segments

```
Compare purchasing behavior across customer segments — show average order value, order frequency, and total revenue per segment.
```

> Source: [`modules/module-06-spark-analytics.md` lines 96–98](modules/module-06-spark-analytics.md)

---

### 29. Visualize monthly revenue trends

```
Create a visualization showing monthly revenue trends with a line chart. Group by year and month.
```

> Source: [`modules/module-06-spark-analytics.md` lines 120–122](modules/module-06-spark-analytics.md)

---

### 30. Product category revenue and order volume comparison

```
Analyze which product categories generate the most revenue and which have the highest order volume. Show a comparison chart.
```

> Source: [`modules/module-06-spark-analytics.md` lines 154–156](modules/module-06-spark-analytics.md)

---

### 31. Cohort analysis by customer signup month

```
Perform a cohort analysis based on customer signup month. For each signup cohort, show how many orders they placed in subsequent months.
```

> Source: [`modules/module-06-spark-analytics.md` lines 177–179](modules/module-06-spark-analytics.md)

---

### 32. Explain Spark code step by step

```
Explain this Spark code step by step.
```

> Source: [`modules/module-06-spark-analytics.md` lines 211–213](modules/module-06-spark-analytics.md)

---

## Module 07 — Machine Learning (Notebooks)

### 33. Feature engineering for repeat-purchase prediction

```
Load the curated e-commerce data and create features for predicting whether a customer will make a repeat purchase. A repeat customer has more than one order.
```

> Source: [`modules/module-07-machine-learning.md` lines 34–36](modules/module-07-machine-learning.md)

---

### 34. Encode categorical features and select final feature set

```
Encode the categorical columns (customer_segment, country) for machine learning and select the final feature set.
```

> Source: [`modules/module-07-machine-learning.md` lines 86–88](modules/module-07-machine-learning.md)

---

### 35. Train a classification model (80/20 split)

```
Train a machine learning model to predict whether a customer will make a repeat purchase. Split the data 80/20, use a classification algorithm, and show training results.
```

> Source: [`modules/module-07-machine-learning.md` lines 127–129](modules/module-07-machine-learning.md)

---

### 36. Evaluate model performance

```
Evaluate the model performance with accuracy, precision, recall, F1-score, and AUC. Show a confusion matrix.
```

> Source: [`modules/module-07-machine-learning.md` lines 165–167](modules/module-07-machine-learning.md)

---

### 37. Visualize feature importance

```
Show the most important features in the model and visualize them in a bar chart.
```

> Source: [`modules/module-07-machine-learning.md` lines 221–223](modules/module-07-machine-learning.md)

---

### 38. Explain model results in business terms

```
Explain the model results in simple business terms.
```

> Source: [`modules/module-07-machine-learning.md` lines 255–257](modules/module-07-machine-learning.md)

---

### 39. Log model and metrics to MLflow

```
Log this model and its metrics to MLflow for experiment tracking.
```

> Source: [`modules/module-07-machine-learning.md` lines 276–278](modules/module-07-machine-learning.md)

---

## Module 08 — Conversational Analytics

### 40. Summarize platform insights for leadership

```
Summarize key insights from this analytics platform that leadership should act on.
```

> Source: [`modules/module-08-conversational-analytics.md` lines 25–27](modules/module-08-conversational-analytics.md)

---

### 41. Executive strategic recommendations

```
If I were a business executive, what decisions should I make based on this data?
```

> Source: [`modules/module-08-conversational-analytics.md` lines 48–50](modules/module-08-conversational-analytics.md)

---

### 42. Customer retention strategy

```
What should our customer retention strategy look like based on the data we've analyzed?
```

> Source: [`modules/module-08-conversational-analytics.md` lines 67–69](modules/module-08-conversational-analytics.md)

---

### 43. Product promotion and discontinuation decisions

```
Which products should we promote more and which should we reconsider, based on the analytics?
```

> Source: [`modules/module-08-conversational-analytics.md` lines 83–85](modules/module-08-conversational-analytics.md)

---

### 44. Surface operational inefficiencies

```
Are there any operational inefficiencies visible in the order data?
```

> Source: [`modules/module-08-conversational-analytics.md` lines 98–100](modules/module-08-conversational-analytics.md)

---

### 45. Generate an executive summary (markdown output)

```
Create a markdown executive summary of the e-commerce analytics platform, including:
1. Platform architecture overview
2. Key data sources and transformations
3. Top business insights
4. ML model findings
5. Recommended next steps
```

> Source: [`modules/module-08-conversational-analytics.md` lines 129–136](modules/module-08-conversational-analytics.md)

---

## Quick Reference Index

| # | Prompt Title | Workload | Module |
|---|---|---|---|
| 1 | Describe workspace and workloads | Copilot (workspace) | 01 |
| 2 | List specific Fabric items | Copilot (workspace) | 01 |
| 3 | Describe logical architecture | Copilot (workspace) | 01 |
| 4 | Create data pipeline (high-level) | Data Pipeline | 02 |
| 5 | Create pipeline with 4 Copy activities | Data Pipeline | 02 |
| 6 | Explain pipeline in business terms | Data Pipeline | 02 |
| 7 | Add daily schedule | Data Pipeline | 02 |
| 8 | Create Dataflow Gen2 (high-level) | Dataflows Gen2 | 03 |
| 9 | Transform customers → dim_customers | Dataflows Gen2 | 03 |
| 10 | Transform products → dim_products | Dataflows Gen2 | 03 |
| 11 | Build fact_sales from orders + items | Dataflows Gen2 | 03 |
| 12 | Optimize transformations | Dataflows Gen2 | 03 |
| 13 | Describe warehouse design | Data Warehouse | 04 |
| 14 | Top 10 products by revenue | Data Warehouse | 04 |
| 15 | Explain SQL and suggest improvements | Data Warehouse | 04 |
| 16 | Revenue by segment per month | Data Warehouse | 04 |
| 17 | Fastest-growing categories (QoQ) | Data Warehouse | 04 |
| 18 | Top states by order volume and AOV | Data Warehouse | 04 |
| 19 | Payment method distribution | Data Warehouse | 04 |
| 20 | Create vw_sales_summary view | Data Warehouse | 04 |
| 21 | Warehouse performance optimizations | Data Warehouse | 04 |
| 22 | Monitor live orders, detect spikes | KQL (Real-Time Intelligence) | 05 |
| 23 | Unusual sales patterns right now | KQL (Real-Time Intelligence) | 05 |
| 24 | Top products last 15 minutes | KQL (Real-Time Intelligence) | 05 |
| 25 | Live orders by state (last hour) | KQL (Real-Time Intelligence) | 05 |
| 26 | Load tables into Spark DataFrames | Spark Notebook | 06 |
| 27 | Analyze purchasing patterns | Spark Notebook | 06 |
| 28 | Compare behavior across segments | Spark Notebook | 06 |
| 29 | Visualize monthly revenue trends | Spark Notebook | 06 |
| 30 | Product category revenue comparison | Spark Notebook | 06 |
| 31 | Cohort analysis by signup month | Spark Notebook | 06 |
| 32 | Explain Spark code step by step | Spark Notebook | 06 |
| 33 | Feature engineering for ML | Data Science Notebook | 07 |
| 34 | Encode categoricals and select features | Data Science Notebook | 07 |
| 35 | Train classifier (80/20 split) | Data Science Notebook | 07 |
| 36 | Evaluate model performance | Data Science Notebook | 07 |
| 37 | Visualize feature importance | Data Science Notebook | 07 |
| 38 | Explain model results in business terms | Data Science Notebook | 07 |
| 39 | Log model to MLflow | Data Science Notebook | 07 |
| 40 | Summarize platform insights for leadership | Any workload | 08 |
| 41 | Executive strategic recommendations | Any workload | 08 |
| 42 | Customer retention strategy | Any workload | 08 |
| 43 | Product promotion decisions | Any workload | 08 |
| 44 | Surface operational inefficiencies | Any workload | 08 |
| 45 | Generate executive summary (markdown) | Notebook (markdown cell) | 08 |
