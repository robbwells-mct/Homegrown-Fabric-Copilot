# Module 3 — Transform Data with Dataflows Gen2

| | |
|---|---|
| **Duration** | 30 minutes |
| **Objective** | Clean and transform data using Copilot + Dataflows Gen2 |
| **Skills** | Dataflows Gen2, Power Query transformations, data cleansing, Copilot prompting |

---

## Background

Raw data is rarely ready for analytics. Column names may be inconsistent, data types incorrect, values missing, or schemas misaligned. **Dataflows Gen2** in Microsoft Fabric provides a low-code transformation engine powered by **Power Query**. With Copilot, you can describe the transformations you need in plain English.

In this module, you'll clean and enrich the raw e-commerce data into curated, analytics-ready tables.

---

## Activity 1: Create a Dataflow Gen2 with Copilot

### Steps

1. In the workspace, click **+ New item** → **Dataflow Gen2**
2. Name it `DF_Transform_ECommerce`
3. In the Dataflow editor, click the **Copilot** pane
4. Enter the following prompt:

```
Create a Dataflow Gen2 to clean and transform the e-commerce order data for analytics.
```

### Expected Copilot Output

Copilot should suggest a dataflow that:
- Connects to the raw Lakehouse tables (`raw_orders`, `raw_customers`, `raw_products`, `raw_order_items`)
- Applies cleaning and transformation steps
- Outputs curated tables

---

## Activity 2: Connect to Source Tables

If Copilot didn't auto-connect to your raw tables, add them manually:

### Steps

1. Click **Get data** → **Lakehouse**
2. Select the `ecommerce_raw` Lakehouse
3. Select these tables:
   - `raw_customers`
   - `raw_products`
   - `raw_orders`
   - `raw_order_items`
4. Click **Next** to load them into the Dataflow

---

## Activity 3: Transform Customers

### Copilot Prompt

```
Clean the customer data:
- Remove rows where email is null
- Standardize country names to uppercase
- Add a column called full_name combining first_name and last_name
- Convert signup_date to Date type
- Rename the output to dim_customers
```

### Expected Transformations

| Step | Description |
|---|---|
| Filter rows | Remove records where `email` is null |
| Transform column | `country` → UPPERCASE |
| Add custom column | `full_name` = `first_name & " " & last_name` |
| Change type | `signup_date` → Date |
| Rename query | `dim_customers` |

### Verify

Preview the `dim_customers` output — confirm:
- No null emails
- Country values are uppercase
- `full_name` column exists
- `signup_date` is Date type

---

## Activity 4: Transform Products

### Copilot Prompt

```
Clean the product data:
- Ensure unit_price is a decimal number
- Trim whitespace from product_name and category
- Add a column called price_tier: "Budget" if under 25, "Mid-Range" if 25-100, "Premium" if over 100
- Rename the output to dim_products
```

### Expected Transformations

| Step | Description |
|---|---|
| Change type | `unit_price` → Decimal |
| Trim columns | `product_name`, `category` → trim whitespace |
| Add conditional column | `price_tier` based on `unit_price` thresholds |
| Rename query | `dim_products` |

---

## Activity 5: Transform Orders + Order Items (Star Schema)

### Copilot Prompt

```
Join orders with order_items on order_id, then:
- Calculate total_revenue as SUM of line_total per order
- Add a column order_year extracted from order_date
- Add a column order_month extracted from order_date
- Filter to only Completed orders
- Rename the output to fact_sales
```

### Expected Transformations

| Step | Description |
|---|---|
| Merge queries | `raw_orders` + `raw_order_items` on `order_id` |
| Group rows | Aggregate `line_total` → `total_revenue` per order |
| Add columns | `order_year`, `order_month` from `order_date` |
| Filter rows | Keep only `order_status = "Completed"` |
| Rename query | `fact_sales` |

---

## Activity 6: Optimize the Transformations

### Copilot Prompt

```
Optimize this transformation for analytics performance and explain why.
```

### Expected Copilot Suggestions

Copilot may recommend:

| Optimization | Reason |
|---|---|
| **Apply filters early** | Reduces data volume before joins |
| **Use column selection** | Drop unnecessary columns to reduce memory |
| **Change data types at source** | Prevents implicit conversions downstream |
| **Use merge instead of append + filter** | More efficient for matching operations |
| **Buffer large tables** | Improves performance for repeated references |

Review Copilot's suggestions and apply any that make sense for your data volume.

---

## Activity 7: Configure Data Destinations

### Steps

1. For each output query (`dim_customers`, `dim_products`, `fact_sales`), configure a destination:
2. Click the query → **Add data destination** → **Lakehouse**
3. Select or create a Lakehouse named `ecommerce_curated`
4. Map each query to a table:

   | Query | Destination Table |
   |---|---|
   | `dim_customers` | `dim_customers` |
   | `dim_products` | `dim_products` |
   | `fact_sales` | `fact_sales` |

5. Set **Update method** to **Replace** for initial load

---

## Activity 8: Publish and Run

### Steps

1. Click **Publish** in the Dataflow toolbar
2. Wait for the dataflow to refresh (this runs the transformations)
3. Monitor progress in the workspace refresh history
4. Once complete, navigate to the `ecommerce_curated` Lakehouse
5. Verify three tables exist:
   - `dim_customers`
   - `dim_products`
   - `fact_sales`
6. Preview each table to confirm transformations applied correctly

---

## Curated Schema Reference

### dim_customers

| Column | Type | Source |
|---|---|---|
| customer_id | INT | raw_customers |
| full_name | STRING | Derived: first_name + last_name |
| email | STRING | raw_customers (non-null) |
| city | STRING | raw_customers |
| state | STRING | raw_customers |
| country | STRING | raw_customers (UPPERCASE) |
| signup_date | DATE | raw_customers |
| customer_segment | STRING | raw_customers |

### dim_products

| Column | Type | Source |
|---|---|---|
| product_id | INT | raw_products |
| product_name | STRING | raw_products (trimmed) |
| category | STRING | raw_products (trimmed) |
| subcategory | STRING | raw_products |
| unit_price | DECIMAL | raw_products |
| supplier | STRING | raw_products |
| price_tier | STRING | Derived: Budget/Mid-Range/Premium |

### fact_sales

| Column | Type | Source |
|---|---|---|
| order_id | INT | raw_orders |
| customer_id | INT | raw_orders |
| order_date | DATETIME | raw_orders |
| payment_method | STRING | raw_orders |
| shipping_city | STRING | raw_orders |
| shipping_state | STRING | raw_orders |
| total_amount | DECIMAL | raw_orders |
| total_revenue | DECIMAL | Aggregated from order_items |
| order_year | INT | Derived from order_date |
| order_month | INT | Derived from order_date |

---

## ✅ Checkpoint

Before proceeding to Module 4, verify:

- [ ] Dataflow `DF_Transform_ECommerce` is published
- [ ] `ecommerce_curated` Lakehouse contains `dim_customers`, `dim_products`, `fact_sales`
- [ ] Data is clean: no null emails, uppercase countries, correct data types
- [ ] `price_tier` column exists in `dim_products`
- [ ] `fact_sales` contains only Completed orders

---

**Next:** [Module 4 — Analyze Data with Fabric Data Warehouse](module-04-data-warehouse.md)
