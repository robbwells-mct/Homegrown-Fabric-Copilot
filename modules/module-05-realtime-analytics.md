# Module 5 — Real-Time Analytics & Live Data Streams

| | |
|---|---|
| **Duration** | 30 minutes |
| **Objective** | Monitor live transactional data for immediate insights using Real-Time Intelligence |
| **Skills** | Eventstream, Eventhouse/KQL Database, KQL queries, real-time dashboards, Copilot |

---

## Background

In e-commerce, real-time data is critical — flash sales, fraud detection, inventory spikes, and trending products all require immediate visibility. **Real-Time Intelligence** in Microsoft Fabric combines **Eventstreams** (for data ingestion), **Eventhouse / KQL Databases** (for querying), and **Real-Time Dashboards** (for visualization).

Copilot can generate **KQL (Kusto Query Language)** queries from natural language to help you analyze streaming data instantly.

---

## Activity 1: Create an Eventhouse and KQL Database

### Steps

1. In the workspace, click **+ New item** → **Eventhouse**
2. Name it `ECommerce_RealTime`
3. This automatically creates a **KQL Database** inside the Eventhouse
4. The KQL Database is where streaming events will land

---

## Activity 2: Create an Eventstream

### Steps

1. In the workspace, click **+ New item** → **Eventstream**
2. Name it `ES_OrderEvents`
3. Configure the source:

### Option A: Sample Data Source (For Lab Purposes)

1. Click **New source** → **Sample data**
2. Select a sample dataset (or use **Custom app** to send data programmatically)
3. If using Custom app, use the connection string provided to send events from the included [streaming_events.json](../data/streaming_events.json) file

### Option B: Custom Events (Python Script)

Use the sample streaming script provided in this lab:

1. Copy the Eventstream **connection string** from the Custom app source
2. Run the Python script `scripts/stream_events.py` (see instructions in the scripts folder)
3. The script sends simulated e-commerce order events every few seconds

### Configure the Destination

1. Click **New destination** → **Eventhouse**
2. Select your `ECommerce_RealTime` Eventhouse
3. Select the KQL Database
4. Create a new table called `OrderEvents`
5. Map the incoming fields:

   | Event Field | Table Column | Type |
   |---|---|---|
   | event_id | event_id | string |
   | event_time | event_time | datetime |
   | order_id | order_id | int |
   | customer_id | customer_id | int |
   | product_id | product_id | int |
   | product_name | product_name | string |
   | category | category | string |
   | quantity | quantity | int |
   | unit_price | unit_price | real |
   | total_amount | total_amount | real |
   | payment_method | payment_method | string |
   | city | city | string |
   | state | state | string |

6. Click **Save** and activate the Eventstream

---

## Activity 3: Query Streaming Data with Copilot

### Steps

1. Open the KQL Database in the Eventhouse
2. Click **New KQL queryset** or open the query editor
3. Open the **Copilot** pane

### Copilot Prompt 1: Setup Monitoring

```
Set up real-time analytics to monitor live e-commerce order events and detect revenue spikes.
```

### Expected KQL (approximate)

```kql
// Revenue per minute — detect spikes
OrderEvents
| where event_time >= ago(1h)
| summarize
    total_revenue = sum(total_amount),
    order_count = count()
    by bin(event_time, 1m)
| order by event_time desc
```

---

### Copilot Prompt 2: Unusual Patterns

```
What unusual sales patterns are occurring right now?
```

### Expected KQL (approximate)

```kql
// Detect anomalies in order volume
OrderEvents
| where event_time >= ago(30m)
| summarize order_count = count(), revenue = sum(total_amount) by bin(event_time, 1m)
| extend avg_orders = avg(order_count)
| where order_count > avg_orders * 2
| order by event_time desc
```

---

### Copilot Prompt 3: Top Products (Live)

```
Which products have the highest sales volume in the last 15 minutes?
```

### Expected KQL

```kql
OrderEvents
| where event_time >= ago(15m)
| summarize
    total_sold = sum(quantity),
    revenue = sum(total_amount)
    by product_name, category
| top 10 by revenue desc
```

---

### Copilot Prompt 4: Geographic Distribution

```
Show a breakdown of live orders by state in the last hour.
```

### Expected KQL

```kql
OrderEvents
| where event_time >= ago(1h)
| summarize
    order_count = count(),
    revenue = sum(total_amount)
    by state
| order by revenue desc
```

---

## Activity 4: Create a Real-Time Dashboard

### Steps

1. From a KQL query result, click **Pin to dashboard**
2. Create a new dashboard named `ECommerce Real-Time Monitor`
3. Pin these visualizations:

| Tile | Query | Visual Type |
|---|---|---|
| Revenue per Minute | Revenue over time (1-min bins) | Line chart |
| Top Products (Live) | Top 10 products by revenue | Bar chart |
| Orders by State | Geographic distribution | Table or Map |
| Order Volume | Count per minute | Area chart |

4. Set the dashboard **auto-refresh** to every 30 seconds
5. Observe the dashboard updating as new events stream in

---

## KQL Reference Queries

Use these if you need to supplement Copilot-generated queries:

### Running Average with Anomaly Detection

```kql
OrderEvents
| where event_time >= ago(2h)
| summarize revenue = sum(total_amount) by bin(event_time, 5m)
| extend rolling_avg = series_fir(pack_array(revenue), dynamic([0.2, 0.2, 0.2, 0.2, 0.2]))
| render timechart
```

### Payment Method Distribution (Live)

```kql
OrderEvents
| where event_time >= ago(1h)
| summarize count() by payment_method
| render piechart
```

### Category Revenue Trend

```kql
OrderEvents
| where event_time >= ago(2h)
| summarize revenue = sum(total_amount) by bin(event_time, 10m), category
| render timechart
```

---

## ✅ Checkpoint

Before proceeding to Module 6, verify:

- [ ] Eventhouse `ECommerce_RealTime` exists with a KQL Database
- [ ] Eventstream `ES_OrderEvents` is active and streaming data
- [ ] `OrderEvents` table is receiving records
- [ ] You queried streaming data using Copilot-generated KQL
- [ ] Real-Time Dashboard is displaying live data

---

**Next:** [Module 6 — Advanced Analytics with Apache Spark](module-06-spark-analytics.md)
