# Module 7 — Machine Learning with Copilot Notebooks

| | |
|---|---|
| **Duration** | 30 minutes |
| **Objective** | Train a machine learning model to predict repeat purchases using natural language prompts |
| **Skills** | Feature engineering, model training, evaluation, MLflow, Copilot code generation |

---

## Background

Microsoft Fabric's **Data Science** experience integrates Apache Spark, Python ML libraries, and **MLflow** for experiment tracking. Copilot can generate end-to-end ML workflows — from feature engineering to model evaluation — based on natural language descriptions.

In this module, you'll predict whether a customer will make a **repeat purchase** based on their historical behavior.

---

## Activity 1: Create a Data Science Notebook

### Steps

1. In the workspace, click **+ New item** → **Notebook**
2. Name it `NB_Repeat_Purchase_Model`
3. Attach the notebook to the **ecommerce_curated** Lakehouse
4. Verify access to `dim_customers`, `dim_products`, and `fact_sales`

---

## Activity 2: Prepare Features with Copilot

### Copilot Prompt (Cell 1)

```
Load the curated e-commerce data and create features for predicting whether a customer will make a repeat purchase. A repeat customer has more than one order.
```

### Expected Generated Code

```python
from pyspark.sql import functions as F

# Load data
df_customers = spark.read.format("delta").load("Tables/dim_customers")
df_sales = spark.read.format("delta").load("Tables/fact_sales")

# Create customer features
df_features = df_sales.groupBy("customer_id").agg(
    F.count("order_id").alias("total_orders"),
    F.sum("total_revenue").alias("total_spend"),
    F.avg("total_amount").alias("avg_order_value"),
    F.min("order_date").alias("first_order_date"),
    F.max("order_date").alias("last_order_date"),
    F.countDistinct("order_month").alias("active_months")
)

# Join with customer demographics
df_features = df_features.join(df_customers.select(
    "customer_id", "customer_segment", "country"
), on="customer_id", how="inner")

# Create target variable: repeat customer (more than 1 order)
df_features = df_features.withColumn(
    "is_repeat_customer",
    F.when(F.col("total_orders") > 1, 1).otherwise(0)
)

# Calculate days between first and last order
df_features = df_features.withColumn(
    "customer_tenure_days",
    F.datediff("last_order_date", "first_order_date")
)

display(df_features)
print(f"Total customers: {df_features.count()}")
print(f"Repeat customers: {df_features.filter(F.col('is_repeat_customer') == 1).count()}")
```

---

## Activity 3: Encode Categorical Features

### Copilot Prompt (Cell 2)

```
Encode the categorical columns (customer_segment, country) for machine learning and select the final feature set.
```

### Expected Generated Code

```python
from pyspark.ml.feature import StringIndexer, OneHotEncoder, VectorAssembler
from pyspark.ml import Pipeline

# Index categorical columns
segment_indexer = StringIndexer(inputCol="customer_segment", outputCol="segment_index", handleInvalid="keep")
country_indexer = StringIndexer(inputCol="country", outputCol="country_index", handleInvalid="keep")

# One-hot encode
segment_encoder = OneHotEncoder(inputCol="segment_index", outputCol="segment_vec")
country_encoder = OneHotEncoder(inputCol="country_index", outputCol="country_vec")

# Assemble feature vector
numeric_features = ["total_orders", "total_spend", "avg_order_value", "active_months", "customer_tenure_days"]
assembler = VectorAssembler(
    inputCols=numeric_features + ["segment_vec", "country_vec"],
    outputCol="features"
)

# Build pipeline
feature_pipeline = Pipeline(stages=[
    segment_indexer, country_indexer,
    segment_encoder, country_encoder,
    assembler
])

df_prepared = feature_pipeline.fit(df_features).transform(df_features)
display(df_prepared.select("customer_id", "features", "is_repeat_customer"))
```

---

## Activity 4: Train the Model

### Copilot Prompt (Cell 3)

```
Train a machine learning model to predict whether a customer will make a repeat purchase. Split the data 80/20, use a classification algorithm, and show training results.
```

### Expected Generated Code

```python
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml.evaluation import BinaryClassificationEvaluator, MulticlassClassificationEvaluator

# Split data
train_data, test_data = df_prepared.randomSplit([0.8, 0.2], seed=42)

print(f"Training set: {train_data.count()} records")
print(f"Test set: {test_data.count()} records")

# Train Random Forest
rf = RandomForestClassifier(
    featuresCol="features",
    labelCol="is_repeat_customer",
    numTrees=100,
    maxDepth=5,
    seed=42
)

model = rf.fit(train_data)

# Make predictions
predictions = model.transform(test_data)
display(predictions.select("customer_id", "is_repeat_customer", "prediction", "probability"))
```

---

## Activity 5: Evaluate the Model

### Copilot Prompt (Cell 4)

```
Evaluate the model performance with accuracy, precision, recall, F1-score, and AUC. Show a confusion matrix.
```

### Expected Generated Code

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, classification_report

# Binary classification metrics
binary_evaluator = BinaryClassificationEvaluator(labelCol="is_repeat_customer")
auc = binary_evaluator.evaluate(predictions, {binary_evaluator.metricName: "areaUnderROC"})

multi_evaluator = MulticlassClassificationEvaluator(labelCol="is_repeat_customer")
accuracy = multi_evaluator.evaluate(predictions, {multi_evaluator.metricName: "accuracy"})
precision = multi_evaluator.evaluate(predictions, {multi_evaluator.metricName: "weightedPrecision"})
recall = multi_evaluator.evaluate(predictions, {multi_evaluator.metricName: "weightedRecall"})
f1 = multi_evaluator.evaluate(predictions, {multi_evaluator.metricName: "f1"})

print("=" * 40)
print("MODEL EVALUATION RESULTS")
print("=" * 40)
print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-Score:  {f1:.4f}")
print(f"AUC-ROC:   {auc:.4f}")

# Confusion matrix
pdf = predictions.select("is_repeat_customer", "prediction").toPandas()
cm = confusion_matrix(pdf["is_repeat_customer"], pdf["prediction"])

fig, ax = plt.subplots(figsize=(6, 5))
ax.imshow(cm, cmap="Blues")
ax.set_xlabel("Predicted")
ax.set_ylabel("Actual")
ax.set_title("Confusion Matrix")
for i in range(2):
    for j in range(2):
        ax.text(j, i, str(cm[i, j]), ha="center", va="center", fontsize=16, color="black")
ax.set_xticks([0, 1])
ax.set_yticks([0, 1])
ax.set_xticklabels(["Non-Repeat", "Repeat"])
ax.set_yticklabels(["Non-Repeat", "Repeat"])
plt.tight_layout()
plt.show()
```

---

## Activity 6: Feature Importance

### Copilot Prompt (Cell 5)

```
Show the most important features in the model and visualize them in a bar chart.
```

### Expected Generated Code

```python
import pandas as pd

# Get feature importance
importances = model.featureImportances.toArray()
feature_names = numeric_features + ["segment_vec", "country_vec"]

# Create DataFrame
df_importance = pd.DataFrame({
    "feature": feature_names[:len(importances)],
    "importance": importances[:len(feature_names)]
}).sort_values("importance", ascending=False)

# Plot
plt.figure(figsize=(10, 6))
plt.barh(df_importance["feature"], df_importance["importance"], color="steelblue")
plt.xlabel("Importance")
plt.title("Feature Importance — Repeat Purchase Prediction")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
```

---

## Activity 7: Interpret Results with Copilot

### Copilot Prompt (Cell 6)

```
Explain the model results in simple business terms.
```

### Expected Copilot Explanation

Copilot should describe:

| Insight | Business Meaning |
|---|---|
| **Accuracy** | How often the model correctly identifies repeat vs. non-repeat customers |
| **Top features** | Which customer behaviors most predict repeat purchases (e.g., order frequency, total spend) |
| **Precision vs. Recall** | Trade-off between catching all repeat customers vs. avoiding false positives |
| **Business recommendation** | Use predictions to target retention campaigns for at-risk customers |

---

## Activity 8: Log Model with MLflow (Optional)

### Copilot Prompt (Cell 7)

```
Log this model and its metrics to MLflow for experiment tracking.
```

### Expected Generated Code

```python
import mlflow

with mlflow.start_run(run_name="repeat_purchase_rf_v1"):
    mlflow.log_param("num_trees", 100)
    mlflow.log_param("max_depth", 5)
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("precision", precision)
    mlflow.log_metric("recall", recall)
    mlflow.log_metric("f1_score", f1)
    mlflow.log_metric("auc_roc", auc)
    mlflow.spark.log_model(model, "repeat_purchase_model")

print("Model logged to MLflow successfully.")
```

---

## Notebook Reference

The complete notebook is available at [notebooks/NB_Repeat_Purchase_Model.ipynb](../notebooks/NB_Repeat_Purchase_Model.ipynb).

---

## ✅ Checkpoint

Before proceeding to Module 8, verify:

- [ ] Notebook `NB_Repeat_Purchase_Model` created and attached to Lakehouse
- [ ] Features engineered from curated data
- [ ] Model trained with 80/20 split
- [ ] Evaluation metrics calculated (accuracy, AUC, etc.)
- [ ] Feature importance chart generated
- [ ] Copilot explained results in business terms
- [ ] (Optional) Model logged to MLflow

---

**Next:** [Module 8 — Conversational Analytics & Decision-Making](module-08-conversational-analytics.md)
