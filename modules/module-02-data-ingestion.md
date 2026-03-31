# Module 2 — Ingest Data with Pipelines (Copilot-Driven)

| | |
|---|---|
| **Duration** | 30 minutes |
| **Objective** | Use Copilot to design a data ingestion pipeline for transactional e-commerce data |
| **Skills** | Data Pipeline creation, Copy Data activity, OneLake storage, Copilot prompting |

---

## Background

Before any analytics can happen, raw data must be brought into the platform. Microsoft Fabric uses **Data Pipelines** (powered by Azure Data Factory) to orchestrate data movement. In this module, you'll use Copilot to generate a pipeline that ingests three core datasets — orders, customers, and products — into **OneLake**, Fabric's unified storage layer.

---

## Pre-Work: Upload Sample Data

Before creating the pipeline, upload the sample data so you have a source to ingest from.

### Option A: Use Lakehouse Files (Recommended)

1. In your workspace, click **+ New item** → **Lakehouse**
2. Name it `ecommerce_raw`
3. Click **Get data** → **Upload files**
4. Upload these files from the `data/` folder in this lab:
   - `customers.csv`
   - `products.csv`
   - `orders.csv`
   - `order_items.csv`
5. Confirm files appear under **Files/** in the Lakehouse

### Option B: Use an Azure Blob Storage Connection

If you have an Azure subscription, upload the CSV files to a blob container and configure a connection in Fabric. This simulates a more realistic enterprise ingestion pattern.

---

## Activity 1: Create a Data Pipeline with Copilot

### Steps

1. In the workspace, click **+ New item** → **Data pipeline**
2. Name it `Pipeline_Ingest_ECommerce`
3. In the pipeline editor, open the **Copilot** pane
4. Enter the following prompt:

```
Create a data pipeline that ingests e-commerce order, customer, and product data into OneLake for analytics.
```

### What Copilot Generates

Copilot should produce a pipeline with activities similar to:

| Activity | Type | Source | Destination |
|---|---|---|---|
| Copy Customers | Copy Data | `customers.csv` | Lakehouse table `raw_customers` |
| Copy Products | Copy Data | `products.csv` | Lakehouse table `raw_products` |
| Copy Orders | Copy Data | `orders.csv` | Lakehouse table `raw_orders` |
| Copy Order Items | Copy Data | `order_items.csv` | Lakehouse table `raw_order_items` |

> **Note:** Copilot may generate a slightly different structure. That's expected — you'll review and refine it.

### If Copilot Needs More Detail

Try a more specific prompt:

```
Create a pipeline with four Copy Data activities:
1. Copy customers.csv from Lakehouse files to a delta table called raw_customers
2. Copy products.csv from Lakehouse files to a delta table called raw_products
3. Copy orders.csv from Lakehouse files to a delta table called raw_orders
4. Copy order_items.csv from Lakehouse files to a delta table called raw_order_items
All tables should be stored in the ecommerce_raw Lakehouse.
```

---

## Activity 2: Review the Generated Pipeline

### Steps

1. Examine each Copy Data activity Copilot created
2. For each activity, verify:

   | Setting | Expected Value |
   |---|---|
   | **Source** | File in Lakehouse (`Files/customers.csv`, etc.) |
   | **Destination** | Delta table in Lakehouse (`Tables/raw_customers`, etc.) |
   | **File format** | CSV (source) → Delta/Parquet (destination) |
   | **Column mapping** | Auto-mapped or explicitly defined |

3. Check the pipeline flow — activities can run in parallel if they're independent

### Manual Adjustments (If Needed)

- If Copilot didn't create all four activities, add the missing ones manually
- If source/sink settings are wrong, update them in the activity properties
- Ensure column names match the CSV headers

---

## Activity 3: Ask Copilot to Explain the Pipeline

Use Copilot to generate a business-friendly explanation.

### Copilot Prompt

```
Explain each step of this pipeline in business terms.
```

### Expected Response

Copilot should describe:
- **What** data is being moved (customer profiles, product catalog, sales orders, line items)
- **Where** it's coming from and going to (raw files → structured tables)
- **Why** each dataset matters for analytics (customer behavior, revenue analysis, inventory)
- **How** the data flows through the pipeline

---

## Activity 4: Configure Pipeline Schedule (Optional)

### Copilot Prompt

```
Add a daily schedule to this pipeline that runs at 2:00 AM UTC.
```

### Manual Steps (If Copilot Doesn't Support Scheduling)

1. Click **Schedule** in the pipeline toolbar
2. Set:
   - **Recurrence:** Daily
   - **Time:** 2:00 AM UTC
   - **Start date:** Today
3. Save the schedule

---

## Activity 5: Run the Pipeline

### Steps

1. Click **Run** (▶) in the pipeline toolbar
2. Monitor the run in the **Output** tab
3. Verify each activity shows **Succeeded** status
4. Navigate to the `ecommerce_raw` Lakehouse
5. Confirm four tables exist under **Tables/**:
   - `raw_customers`
   - `raw_products`
   - `raw_orders`
   - `raw_order_items`
6. Preview each table to verify data loaded correctly

### Troubleshooting

| Issue | Resolution |
|---|---|
| Activity fails with "file not found" | Verify CSV files are uploaded to `Files/` in the Lakehouse |
| Column mapping errors | Check that CSV header names match expected columns |
| Permission denied | Ensure you have Contributor access to the workspace |

---

## Data Schema Reference

### raw_customers

| Column | Type | Description |
|---|---|---|
| customer_id | INT | Unique customer identifier |
| first_name | STRING | Customer first name |
| last_name | STRING | Customer last name |
| email | STRING | Email address |
| city | STRING | City of residence |
| state | STRING | State/province |
| country | STRING | Country |
| signup_date | DATE | Account creation date |
| customer_segment | STRING | Segment: Premium, Standard, Basic |

### raw_products

| Column | Type | Description |
|---|---|---|
| product_id | INT | Unique product identifier |
| product_name | STRING | Product display name |
| category | STRING | Product category |
| subcategory | STRING | Product subcategory |
| unit_price | DECIMAL | Price per unit (USD) |
| supplier | STRING | Supplier name |

### raw_orders

| Column | Type | Description |
|---|---|---|
| order_id | INT | Unique order identifier |
| customer_id | INT | FK → customers |
| order_date | DATETIME | When the order was placed |
| order_status | STRING | Status: Completed, Pending, Cancelled, Returned |
| payment_method | STRING | Payment type |
| shipping_city | STRING | Delivery city |
| shipping_state | STRING | Delivery state |
| shipping_country | STRING | Delivery country |
| total_amount | DECIMAL | Order total (USD) |

### raw_order_items

| Column | Type | Description |
|---|---|---|
| order_item_id | INT | Unique line item identifier |
| order_id | INT | FK → orders |
| product_id | INT | FK → products |
| quantity | INT | Units ordered |
| unit_price | DECIMAL | Price per unit at time of purchase |
| discount_pct | DECIMAL | Discount applied (0–0.30) |
| line_total | DECIMAL | quantity × unit_price × (1 - discount_pct) |

---

## ✅ Checkpoint

Before proceeding to Module 3, verify:

- [ ] Pipeline `Pipeline_Ingest_ECommerce` exists in the workspace
- [ ] Pipeline ran successfully
- [ ] Four raw tables exist in the `ecommerce_raw` Lakehouse
- [ ] You can preview data in each table
- [ ] Copilot explained the pipeline in business terms

---

**Next:** [Module 3 — Transform Data with Dataflows Gen2](module-03-dataflows-gen2.md)
