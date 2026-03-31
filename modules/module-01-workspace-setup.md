# Module 1 — Fabric Workspace & Copilot Orientation

| | |
|---|---|
| **Duration** | 20 minutes |
| **Objective** | Create a centralized Fabric workspace and understand how Copilot assists across workloads |
| **Skills** | Workspace creation, Copilot basics, workload navigation |

---

## Background

Microsoft Fabric consolidates multiple analytics services — Data Engineering, Data Warehouse, Real-Time Intelligence, Data Science, and more — into a single SaaS platform. **Copilot** is embedded across these workloads, enabling you to describe what you want in natural language instead of manually configuring each component.

In this module, you'll create the workspace that will house your entire e-commerce analytics solution and verify that Copilot is ready to help.

---

## Activity 1: Create a New Fabric Workspace

### Steps

1. Navigate to [https://app.fabric.microsoft.com](https://app.fabric.microsoft.com)
2. Sign in with your organizational account
3. In the left navigation pane, select **Workspaces**
4. Click **+ New workspace**
5. Configure the workspace:

   | Setting | Value |
   |---|---|
   | **Name** | `ECommerce-Enterprise-Analytics` |
   | **Description** | `Enterprise analytics solution for e-commerce — built with Copilot` |
   | **License mode** | Fabric capacity (or Trial) |
   | **Advanced** → Default storage format | Leave as default |

6. Click **Apply**

### What You Created

Your workspace is a logical container that will hold all Fabric items: pipelines, warehouses, notebooks, eventstreams, ML models, and more. Everything in this lab lives in this single workspace.

---

## Activity 2: Confirm Copilot Is Enabled

### Steps

1. Open your new `ECommerce-Enterprise-Analytics` workspace
2. Look for the **Copilot** button (sparkle icon ✨) in the top toolbar
3. Click it to open the Copilot chat pane
4. If Copilot is not visible:
   - Ask your Fabric admin to enable **Copilot and Azure OpenAI Service** in the **Tenant Admin Settings**
   - Navigate to **Admin Portal** → **Tenant settings** → search for "Copilot"
   - Ensure the toggle is **Enabled** for your capacity

> **Note:** Copilot requires Fabric F64 capacity or higher (or a Fabric trial capacity). It must be explicitly enabled by a tenant administrator.

---

## Activity 3: Explore Copilot Entry Points

Copilot appears in different contexts depending on which Fabric workload you're using. Take a few minutes to explore:

| Workload | Where Copilot Appears | What It Does |
|---|---|---|
| **Data Factory** (Pipelines) | Pipeline editor pane | Generates pipeline activities and configurations |
| **Data Factory** (Dataflows Gen2) | Dataflow editor | Suggests transformations, joins, and column mappings |
| **Data Warehouse** | SQL query editor | Writes T-SQL queries from natural language |
| **Real-Time Intelligence** | KQL queryset editor | Generates KQL queries for streaming data |
| **Data Engineering** (Notebooks) | Notebook cell assistant | Writes PySpark / Spark SQL code |
| **Data Science** (Notebooks) | Notebook cell assistant | Generates ML training code, visualizations |
| **Power BI** | Report builder | Creates visuals and DAX measures |

### Exploration Steps

1. From the workspace, click **+ New item**
2. Browse the available item types — notice the categories:
   - Data Engineering
   - Data Warehouse
   - Real-Time Intelligence
   - Data Science
   - Power BI
3. **Do not create anything yet** — just familiarize yourself with the options
4. Return to the workspace home

---

## Activity 4: Ask Copilot About Your Solution

Now use Copilot to get an overview of the analytics workloads you'll need.

### Copilot Prompt

Open the Copilot pane and enter:

```
Explain what this Fabric workspace will be used for and which analytics workloads I should create for an enterprise e-commerce analytics solution.
```

### Expected Copilot Outcomes

Copilot should describe some or all of the following:

| Workload | Purpose in This Solution |
|---|---|
| **Data Pipeline** | Ingest raw order, customer, and product data into OneLake |
| **Dataflows Gen2** | Clean, transform, and standardize raw data into analytics-ready tables |
| **Fabric Data Warehouse** | Store curated data; run SQL-based analytics on sales, customers, and products |
| **Real-Time Intelligence** | Monitor live order events; detect revenue spikes and anomalies in real time |
| **Spark Notebooks** | Perform large-scale data analysis, customer segmentation, and trend detection |
| **ML Models** | Train predictive models (e.g., repeat purchases, churn) |
| **Power BI Reports** | Visualize KPIs for business stakeholders |

### If Copilot's Response Is Partial

Try refining with follow-up prompts:

```
What specific Fabric items should I create for data ingestion, transformation, warehousing, real-time monitoring, and machine learning?
```

```
Describe the logical architecture for this solution, from raw data to executive dashboards.
```

---

## Copilot Behavior by Workload — Reference

Understanding how Copilot behaves differently in each workload is key to using it effectively:

### Data Factory (Pipelines)
- Copilot generates **pipeline activities** (Copy Data, ForEach, Set Variable)
- It configures **source/sink connections** based on your description
- It can suggest **scheduling** and **parameterization**

### Dataflows Gen2
- Copilot generates **Power Query M transformations**
- It can add columns, filter rows, merge tables, and reshape data
- It explains transformations in natural language

### Data Warehouse
- Copilot writes **T-SQL** queries from business questions
- It can explain query logic and suggest optimizations
- It generates **DDL** (CREATE TABLE, views) from descriptions

### Real-Time Intelligence
- Copilot generates **KQL** (Kusto Query Language) for streaming data
- It can create time-series analyses and anomaly detection queries
- It helps configure eventstream connections

### Notebooks (Spark / Data Science)
- Copilot writes **PySpark**, **Spark SQL**, and **Python** code
- It can generate entire analysis workflows from a single prompt
- It explains code step by step when asked
- In Data Science context, it generates ML training and evaluation code

---

## ✅ Checkpoint

Before proceeding to Module 2, verify:

- [ ] Workspace `ECommerce-Enterprise-Analytics` is created
- [ ] Copilot is visible and responding in the workspace
- [ ] You understand which Fabric workloads you'll use in upcoming modules
- [ ] You've read Copilot's description of the solution architecture

---

**Next:** [Module 2 — Ingest Data with Pipelines](module-02-data-ingestion.md)
