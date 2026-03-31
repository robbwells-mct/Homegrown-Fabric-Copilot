# Module 6 — Advanced Analytics with Apache Spark

| | |
|---|---|
| **Duration** | 30 minutes |
| **Objective** | Use Copilot + Apache Spark for large-scale data analysis in Fabric Notebooks |
| **Skills** | Fabric Notebooks, PySpark, Spark SQL, customer analytics, Copilot code generation |

---

## Background

Apache Spark in Microsoft Fabric provides distributed processing for large-scale analytics. **Fabric Notebooks** integrate directly with **OneLake** and support PySpark, Spark SQL, Scala, and R. Copilot in Notebooks acts as a coding assistant — it generates code cells from natural language descriptions, explains existing code, and suggests optimizations.

In this module, you'll use Copilot to analyze customer purchasing patterns and identify trends — without writing Spark code manually.

---

## Activity 1: Create a Fabric Notebook

### Steps

1. In the workspace, click **+ New item** → **Notebook**
2. Name it `NB_Customer_Analytics`
3. Attach the notebook to the **ecommerce_curated** Lakehouse:
   - Click **Lakehouses** in the left Explorer pane
   - Click **Add** → select `ecommerce_curated`
4. Confirm you can see `dim_customers`, `dim_products`, and `fact_sales` in the Tables section

---

## Activity 2: Load Data with Copilot

### Copilot Prompt (Cell 1)

Click **Copilot** (or use the inline `# comment` prompt) and enter:

```
Load the dim_customers, dim_products, and fact_sales tables from the Lakehouse into Spark DataFrames.
```

### Expected Generated Code

```python
# Load curated tables
df_customers = spark.read.format("delta").load("Tables/dim_customers")
df_products = spark.read.format("delta").load("Tables/dim_products")
df_sales = spark.read.format("delta").load("Tables/fact_sales")

# Display record counts
print(f"Customers: {df_customers.count()}")
print(f"Products: {df_products.count()}")
print(f"Sales: {df_sales.count()}")
```

Run the cell to verify data loads successfully.

---

## Activity 3: Customer Purchasing Patterns

### Copilot Prompt (Cell 2)

```
Use Apache Spark to analyze customer purchasing patterns and identify trends.
```

### Expected Generated Code (approximate)

```python
from pyspark.sql import functions as F

# Join sales with customers
df_customer_sales = df_sales.join(df_customers, on="customer_id", how="inner")

# Customer purchase frequency and total spend
df_customer_summary = df_customer_sales.groupBy(
    "customer_id", "full_name", "customer_segment"
).agg(
    F.count("order_id").alias("total_orders"),
    F.sum("total_revenue").alias("lifetime_revenue"),
    F.avg("total_amount").alias("avg_order_value"),
    F.min("order_date").alias("first_purchase"),
    F.max("order_date").alias("last_purchase")
).orderBy(F.desc("lifetime_revenue"))

display(df_customer_summary)
```

---

## Activity 4: Segment Analysis

### Copilot Prompt (Cell 3)

```
Compare purchasing behavior across customer segments — show average order value, order frequency, and total revenue per segment.
```

### Expected Generated Code

```python
df_segment_analysis = df_customer_sales.groupBy("customer_segment").agg(
    F.countDistinct("customer_id").alias("unique_customers"),
    F.count("order_id").alias("total_orders"),
    F.sum("total_revenue").alias("total_revenue"),
    F.avg("total_amount").alias("avg_order_value"),
    F.round(F.count("order_id") / F.countDistinct("customer_id"), 2).alias("avg_orders_per_customer")
)

display(df_segment_analysis)
```

---

## Activity 5: Monthly Revenue Trends

### Copilot Prompt (Cell 4)

```
Create a visualization showing monthly revenue trends with a line chart. Group by year and month.
```

### Expected Generated Code

```python
import matplotlib.pyplot as plt

df_monthly = df_sales.groupBy("order_year", "order_month").agg(
    F.sum("total_revenue").alias("monthly_revenue"),
    F.count("order_id").alias("order_count")
).orderBy("order_year", "order_month")

# Convert to Pandas for plotting
pdf_monthly = df_monthly.toPandas()
pdf_monthly["period"] = pdf_monthly["order_year"].astype(str) + "-" + pdf_monthly["order_month"].astype(str).str.zfill(2)

plt.figure(figsize=(14, 6))
plt.plot(pdf_monthly["period"], pdf_monthly["monthly_revenue"], marker="o", linewidth=2)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (USD)")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
```

---

## Activity 6: Product Category Deep Dive

### Copilot Prompt (Cell 5)

```
Analyze which product categories generate the most revenue and which have the highest order volume. Show a comparison chart.
```

### Expected Generated Code

```python
df_category = df_sales.join(df_products, on="product_id", how="inner") \
    .groupBy("category").agg(
        F.sum("total_revenue").alias("total_revenue"),
        F.count("order_id").alias("order_count"),
        F.avg("total_amount").alias("avg_order_value")
    ).orderBy(F.desc("total_revenue"))

display(df_category)
```

---

## Activity 7: Cohort Analysis

### Copilot Prompt (Cell 6)

```
Perform a cohort analysis based on customer signup month. For each signup cohort, show how many orders they placed in subsequent months.
```

### Expected Generated Code (simplified)

```python
from pyspark.sql.functions import date_format, datediff, floor

# Add signup cohort
df_cohort = df_customer_sales.withColumn(
    "signup_cohort", date_format("signup_date", "yyyy-MM")
).withColumn(
    "months_since_signup",
    floor(datediff("order_date", "signup_date") / 30)
)

df_cohort_summary = df_cohort.groupBy("signup_cohort", "months_since_signup").agg(
    F.countDistinct("customer_id").alias("active_customers"),
    F.sum("total_revenue").alias("cohort_revenue")
).orderBy("signup_cohort", "months_since_signup")

display(df_cohort_summary)
```

---

## Activity 8: Ask Copilot to Explain the Code

### Copilot Prompt

Select any cell and ask:

```
Explain this Spark code step by step.
```

### Expected Response

Copilot should:
- Describe what each line or block does
- Explain the transformations (joins, aggregations, window functions)
- Note the data flow from input to output
- Highlight any performance considerations

---

## Notebook Reference

The complete notebook is available at [notebooks/NB_Customer_Analytics.ipynb](../notebooks/NB_Customer_Analytics.ipynb). You can import this into Fabric if you prefer to start with pre-built cells and modify them.

---

## ✅ Checkpoint

Before proceeding to Module 7, verify:

- [ ] Notebook `NB_Customer_Analytics` is created and attached to Lakehouse
- [ ] Data loaded successfully into DataFrames
- [ ] Customer purchasing patterns analyzed
- [ ] Monthly revenue trend visualization generated
- [ ] Copilot explained the code in plain English
- [ ] All cells executed without errors

---

**Next:** [Module 7 — Machine Learning with Copilot Notebooks](module-07-machine-learning.md)
