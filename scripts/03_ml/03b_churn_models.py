"""
Churn Prediction Models
========================
Trains and evaluates 3 models:
1. Logistic Regression (interpretable baseline)
2. Random Forest (ensemble for comparison)
3. K-Means Clustering (unsupervised customer segmentation)

Outputs:
- Model comparison table (CSV)
- Feature importance (CSV)
- AUC-ROC curve (PNG)
- Confusion matrix (PNG)
- K-Means cluster scatter plot (PNG)
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, roc_curve,
    confusion_matrix, classification_report
)

# -----------------------
# Configuration
# -----------------------
DATA_PATH = os.path.join("data", "analytics", "ml_ready_dataset.csv")
OUTPUT_DIR = os.path.join("data", "analytics")
SCREENSHOT_DIR = "screenshots"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

# Dark theme for plots (matches Power BI dashboard)
plt.rcParams.update({
    "figure.facecolor": "#0D0D0D",
    "axes.facecolor": "#1A1A2E",
    "axes.edgecolor": "#333333",
    "axes.labelcolor": "#FFFFFF",
    "text.color": "#FFFFFF",
    "xtick.color": "#B0B0B0",
    "ytick.color": "#B0B0B0",
    "grid.color": "#333333",
    "grid.alpha": 0.3,
    "font.size": 11
})

# -----------------------
# Load data
# -----------------------
df = pd.read_csv(DATA_PATH)
print(f"Loaded ML dataset: {df.shape[0]} rows, {df.shape[1]} columns")

# Separate features and target
X = df.drop(columns=["churn_flag"])
y = df["churn_flag"]

print(f"\nTarget distribution:\n{y.value_counts().to_string()}")
print(f"Churn rate: {y.mean():.2%}")

# -----------------------
# Train/Test Split
# -----------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)
print(f"\nTrain: {X_train.shape[0]} | Test: {X_test.shape[0]}")

# -----------------------
# Scale features
# -----------------------
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ============================================================
# MODEL 1: Logistic Regression
# ============================================================
print("\n" + "="*50)
print("LOGISTIC REGRESSION")
print("="*50)

lr = LogisticRegression(max_iter=1000, random_state=42)
lr.fit(X_train_scaled, y_train)
y_pred_lr = lr.predict(X_test_scaled)
y_prob_lr = lr.predict_proba(X_test_scaled)[:, 1]

lr_metrics = {
    "Model": "Logistic Regression",
    "Accuracy": round(accuracy_score(y_test, y_pred_lr), 4),
    "Precision": round(precision_score(y_test, y_pred_lr), 4),
    "Recall": round(recall_score(y_test, y_pred_lr), 4),
    "F1_Score": round(f1_score(y_test, y_pred_lr), 4),
    "AUC_ROC": round(roc_auc_score(y_test, y_prob_lr), 4)
}

print(f"Accuracy: {lr_metrics['Accuracy']}")
print(f"AUC-ROC:  {lr_metrics['AUC_ROC']}")
print(classification_report(y_test, y_pred_lr, target_names=["Retained", "Churned"]))

# ============================================================
# MODEL 2: Random Forest
# ============================================================
print("\n" + "="*50)
print("RANDOM FOREST")
print("="*50)

rf = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    min_samples_split=5,
    random_state=42,
    n_jobs=-1
)
rf.fit(X_train_scaled, y_train)
y_pred_rf = rf.predict(X_test_scaled)
y_prob_rf = rf.predict_proba(X_test_scaled)[:, 1]

rf_metrics = {
    "Model": "Random Forest",
    "Accuracy": round(accuracy_score(y_test, y_pred_rf), 4),
    "Precision": round(precision_score(y_test, y_pred_rf), 4),
    "Recall": round(recall_score(y_test, y_pred_rf), 4),
    "F1_Score": round(f1_score(y_test, y_pred_rf), 4),
    "AUC_ROC": round(roc_auc_score(y_test, y_prob_rf), 4)
}

print(f"Accuracy: {rf_metrics['Accuracy']}")
print(f"AUC-ROC:  {rf_metrics['AUC_ROC']}")
print(classification_report(y_test, y_pred_rf, target_names=["Retained", "Churned"]))

# ============================================================
# Save Model Comparison
# ============================================================
results_df = pd.DataFrame([lr_metrics, rf_metrics])
results_path = os.path.join(OUTPUT_DIR, "model_results.csv")
results_df.to_csv(results_path, index=False)
print(f"\nModel comparison saved to {results_path}")
print(results_df.to_string(index=False))

# ============================================================
# Feature Importance (Random Forest)
# ============================================================
importance_df = pd.DataFrame({
    "feature": X.columns,
    "importance": rf.feature_importances_
}).sort_values("importance", ascending=False)

importance_path = os.path.join(OUTPUT_DIR, "feature_importance.csv")
importance_df.to_csv(importance_path, index=False)
print(f"\nFeature importance saved to {importance_path}")
print(importance_df.head(10).to_string(index=False))

# ============================================================
# PLOT 1: AUC-ROC Curves
# ============================================================
fig, ax = plt.subplots(figsize=(8, 6))

fpr_lr, tpr_lr, _ = roc_curve(y_test, y_prob_lr)
fpr_rf, tpr_rf, _ = roc_curve(y_test, y_prob_rf)

ax.plot(fpr_lr, tpr_lr, color="#4A90D9", lw=2,
        label=f"Logistic Regression (AUC = {lr_metrics['AUC_ROC']:.2f})")
ax.plot(fpr_rf, tpr_rf, color="#E94560", lw=2,
        label=f"Random Forest (AUC = {rf_metrics['AUC_ROC']:.2f})")
ax.plot([0, 1], [0, 1], color="#555555", lw=1, linestyle="--", label="Random (AUC = 0.50)")

ax.set_xlabel("False Positive Rate", fontsize=12)
ax.set_ylabel("True Positive Rate", fontsize=12)
ax.set_title("AUC-ROC Curve — Churn Prediction Models", fontsize=14, fontweight="bold")
ax.legend(loc="lower right", fontsize=10, facecolor="#1A1A2E", edgecolor="#333333")
ax.grid(True, alpha=0.2)

plt.tight_layout()
roc_path = os.path.join(SCREENSHOT_DIR, "auc_roc_curve.png")
plt.savefig(roc_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"\nAUC-ROC curve saved to {roc_path}")

# ============================================================
# PLOT 2: Confusion Matrix (Best Model)
# ============================================================
best_model_name = results_df.loc[results_df["AUC_ROC"].idxmax(), "Model"]
best_preds = y_pred_rf if best_model_name == "Random Forest" else y_pred_lr

cm = confusion_matrix(y_test, best_preds)

fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(
    cm, annot=True, fmt="d", cmap="RdBu_r",
    xticklabels=["Retained", "Churned"],
    yticklabels=["Retained", "Churned"],
    ax=ax, linewidths=0.5, linecolor="#333333",
    annot_kws={"size": 14, "fontweight": "bold"}
)
ax.set_xlabel("Predicted", fontsize=12)
ax.set_ylabel("Actual", fontsize=12)
ax.set_title(f"Confusion Matrix — {best_model_name}", fontsize=14, fontweight="bold")

plt.tight_layout()
cm_path = os.path.join(SCREENSHOT_DIR, "confusion_matrix.png")
plt.savefig(cm_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"Confusion matrix saved to {cm_path}")

# ============================================================
# PLOT 3: Feature Importance (Top 10)
# ============================================================
top10 = importance_df.head(10).sort_values("importance", ascending=True)

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(top10["feature"], top10["importance"], color="#4A90D9", height=0.6)

# Highlight top feature
bars[-1].set_color("#E94560")

ax.set_xlabel("Importance", fontsize=12)
ax.set_title("Top 10 Feature Importance — Random Forest", fontsize=14, fontweight="bold")
ax.grid(True, axis="x", alpha=0.2)

# Data labels
for bar, val in zip(bars, top10["importance"]):
    ax.text(val + 0.002, bar.get_y() + bar.get_height()/2,
            f"{val:.3f}", va="center", fontsize=10, color="#FFFFFF")

plt.tight_layout()
fi_path = os.path.join(SCREENSHOT_DIR, "feature_importance.png")
plt.savefig(fi_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"Feature importance chart saved to {fi_path}")

# ============================================================
# MODEL 3: K-Means Clustering (Unsupervised Segmentation)
# ============================================================
print("\n" + "="*50)
print("K-MEANS CLUSTERING")
print("="*50)

# Use numerical features for clustering
cluster_features = ["tenure", "monthly_charges", "total_charges"]
X_cluster = df[cluster_features].copy()
X_cluster["total_charges"] = pd.to_numeric(X_cluster["total_charges"], errors="coerce").fillna(0)

# Scale for clustering
scaler_km = StandardScaler()
X_cluster_scaled = scaler_km.fit_transform(X_cluster)

# Fit K-Means (3 segments: high-risk, medium-risk, low-risk)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_cluster_scaled)

# Cluster analysis
cluster_summary = df.groupby("cluster").agg(
    customers=("churn_flag", "count"),
    churn_rate=("churn_flag", "mean"),
    avg_tenure=("tenure", "mean"),
    avg_monthly_charges=("monthly_charges", "mean"),
    avg_total_charges=("total_charges", "mean")
).round(3)

# Label clusters by churn rate
cluster_labels = cluster_summary["churn_rate"].sort_values(ascending=False)
label_map = {}
risk_labels = ["High-Risk", "Medium-Risk", "Low-Risk"]
for i, (cluster_id, _) in enumerate(cluster_labels.items()):
    label_map[cluster_id] = risk_labels[i]

df["cluster_label"] = df["cluster"].map(label_map)
cluster_summary.index = cluster_summary.index.map(label_map)

print("\nCluster Summary:")
print(cluster_summary.to_string())

# Save cluster assignments
cluster_path = os.path.join(OUTPUT_DIR, "customer_clusters.csv")
df[["cluster", "cluster_label", "tenure", "monthly_charges", "total_charges", "churn_flag"]].to_csv(
    cluster_path, index=False
)
print(f"\nCluster assignments saved to {cluster_path}")

# ============================================================
# PLOT 4: K-Means Cluster Scatter Plot
# ============================================================
fig, ax = plt.subplots(figsize=(8, 6))

colors = {"High-Risk": "#E94560", "Medium-Risk": "#F5A623", "Low-Risk": "#4A90D9"}

for label, color in colors.items():
    mask = df["cluster_label"] == label
    ax.scatter(
        df.loc[mask, "tenure"],
        df.loc[mask, "monthly_charges"],
        c=color, label=label, alpha=0.5, s=20, edgecolors="none"
    )

ax.set_xlabel("Tenure (Months)", fontsize=12)
ax.set_ylabel("Monthly Charges (£)", fontsize=12)
ax.set_title("Customer Segments — K-Means Clustering", fontsize=14, fontweight="bold")
ax.legend(fontsize=10, facecolor="#1A1A2E", edgecolor="#333333", loc="upper right")
ax.grid(True, alpha=0.2)

plt.tight_layout()
scatter_path = os.path.join(SCREENSHOT_DIR, "kmeans_clusters.png")
plt.savefig(scatter_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"K-Means cluster scatter saved to {scatter_path}")

# ============================================================
# Final Summary
# ============================================================
print("\n" + "="*50)
print("ALL OUTPUTS GENERATED")
print("="*50)
print(f"  Model Results:       {results_path}")
print(f"  Feature Importance:  {importance_path}")
print(f"  Cluster Assignments: {cluster_path}")
print(f"  AUC-ROC Curve:       {roc_path}")
print(f"  Confusion Matrix:    {cm_path}")
print(f"  Feature Importance:  {fi_path}")
print(f"  K-Means Scatter:     {scatter_path}")
