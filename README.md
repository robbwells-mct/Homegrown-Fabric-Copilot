# Microsoft Fabric Foundation: Enterprise Analytics with Copilot

## Lab Overview

In this lab, participants use **Microsoft Fabric** and **Copilot** to build an end-to-end enterprise analytics solution for an e-commerce business. Instead of writing code first, participants describe intent in natural language, and Copilot generates pipelines, transformations, queries, Spark code, and analytical insights.

Participants will experience how Microsoft Fabric acts as a single, integrated analytics platform, enabling:

- Data ingestion
- Scalable storage
- Real-time analytics
- Advanced Spark processing
- Machine learning
- Conversational analytics

## Prerequisites

| Requirement | Details |
|---|---|
| Microsoft Fabric capacity | F64 or higher (trial capacity works) |
| Copilot enabled | Tenant admin must enable Copilot in Fabric |
| Browser | Microsoft Edge or Google Chrome (latest) |
| Permissions | Fabric workspace admin or contributor role |
| Azure subscription | Optional — needed only for external data sources |

## Learning Objectives

By completing this lab, participants will:

1. Use Copilot in Microsoft Fabric to design analytics solutions
2. Ingest and prepare transactional e-commerce data
3. Analyze large datasets using Fabric Data Warehouse
4. Perform real-time analytics on streaming data
5. Use Apache Spark notebooks for advanced analytics
6. Train and evaluate machine learning models
7. Design transformations using Dataflows Gen2
8. Make data-driven decisions using natural language

## Lab Scenario

You are part of the **Enterprise Analytics Team** for an e-commerce retailer. Leadership wants a near-real-time analytics platform to:

- Monitor sales transactions
- Analyze customer behavior
- Detect trends as they happen
- Enable analysts to ask questions in plain English

Your task is to build this solution using **Microsoft Fabric + Copilot**.

## Lab Modules

| Module | Title | Duration (est.) |
|---|---|---|
| [Module 1](modules/module-01-workspace-setup.md) | Fabric Workspace & Copilot Orientation | 20 min |
| [Module 2](modules/module-02-data-ingestion.md) | Ingest Data with Pipelines (Copilot-Driven) | 30 min |
| [Module 3](modules/module-03-dataflows-gen2.md) | Transform Data with Dataflows Gen2 | 30 min |
| [Module 4](modules/module-04-data-warehouse.md) | Analyze Data with Fabric Data Warehouse | 30 min |
| [Module 5](modules/module-05-realtime-analytics.md) | Real-Time Analytics & Live Data Streams | 30 min |
| [Module 6](modules/module-06-spark-analytics.md) | Advanced Analytics with Apache Spark | 30 min |
| [Module 7](modules/module-07-machine-learning.md) | Machine Learning with Copilot Notebooks | 30 min |
| [Module 8](modules/module-08-conversational-analytics.md) | Conversational Analytics & Decision-Making | 20 min |

**Total estimated duration: 3.5 – 4 hours**

## Solution Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Microsoft Fabric Workspace                       │
│                   "ECommerce-Enterprise-Analytics"                    │
│                                                                       │
│  ┌──────────────┐   ┌──────────────┐   ┌───────────────────────┐    │
│  │  Data         │   │  Dataflows   │   │  Fabric Data          │    │
│  │  Pipeline     │──▶│  Gen2        │──▶│  Warehouse            │    │
│  │  (Ingestion)  │   │  (Transform) │   │  (Curated Analytics)  │    │
│  └──────────────┘   └──────────────┘   └───────────────────────┘    │
│         │                                        │                    │
│         ▼                                        ▼                    │
│  ┌──────────────┐                       ┌───────────────────────┐    │
│  │  OneLake     │                       │  Copilot              │    │
│  │  (Storage)   │◀─────────────────────▶│  (Natural Language)   │    │
│  └──────────────┘                       └───────────────────────┘    │
│         │                                        │                    │
│         ▼                                        ▼                    │
│  ┌──────────────┐   ┌──────────────┐   ┌───────────────────────┐    │
│  │  Eventstream  │   │  Spark       │   │  ML Model             │    │
│  │  (Real-Time)  │   │  Notebook    │   │  (Predictions)        │    │
│  └──────────────┘   └──────────────┘   └───────────────────────┘    │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │                    Copilot (AI Assistant)                       │  │
│  │  Assists across ALL workloads: Pipelines, SQL, Spark, ML, KQL │  │
│  └────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
```

## Sample Data

This lab includes sample e-commerce datasets in the `data/` folder:

| File | Description | Records |
|---|---|---|
| `customers.csv` | Customer profile data | 500 |
| `products.csv` | Product catalog | 200 |
| `orders.csv` | Order transactions | 5,000 |
| `order_items.csv` | Line items per order | 12,000 |
| `streaming_events.json` | Sample real-time order events | 100 |

## Getting Started

1. Clone or download this repository
2. Read through the modules in order (Module 1 → Module 8)
3. Follow the step-by-step instructions in each module
4. Use the Copilot prompts provided — adjust them as needed
5. Verify your progress at each ✅ Checkpoint

## Tips for Success

- **Read prompts carefully** before entering them into Copilot
- **Iterate on prompts** — if the first result isn't ideal, refine your question
- **Check Copilot's work** — always review generated code and pipelines
- **Use the sample data** provided to ensure consistent results
- **Take notes** on what Copilot does well and where you needed to adjust
