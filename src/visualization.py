import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

#Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"
GRAPH_DIR = BASE_DIR / "graphs"

GRAPH_DIR.mkdir(parents=True, exist_ok=True)

#Load model comparison results
results = pd.read_csv(REPORT_DIR / "model_comparison.csv")

#1. Accuracy comparison graph
plt.figure(figsize=(10, 6))

sns.barplot(data=results, x="Model", y="Accuracy")
plt.title("Model Accuracy Comparison")
plt.ylabel("Accuracy")
plt.xlabel("Machine Learning Model")
plt.ylim(0, 1)
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(GRAPH_DIR / "accuracy_comparison.png")
plt.close()

#2 Precision, Recall, and F1-Score graph
metrics = results.melt(id_vars="Model", value_vars=["Precision", "Recall", "F1 Score"], var_name="Metric", value_name="Score")
plt.figure(figsize=(12, 6))

sns.barplot(data=metrics, x="Model", y="Score", hue="Metric")
plt.title("Model Performance Comparison")
plt.ylim(0,1)
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(GRAPH_DIR / "performance_comparison.png")
plt.close()

#3 Confusion matrix heatmap 
confusion_files = list(REPORT_DIR.glob("*confusion_matrix.csv"))

for file_path in confusion_files:
    cm =pd.read_csv(file_path, index_col=0)
    plt.figure(figsize=(18, 15))
    sns.heatmap(cm, cmap="Blues", annot=False, fmt="d")
    plt.title(file_path.stem.replace("_", " ").title())
    plt.ylabel("Actual Disease")
    plt.xlabel("Predicted Disease")
    plt.xticks(rotation=90)
    plt.yticks(rotation=0)
    plt.tight_layout()
    output_file = GRAPH_DIR / f"{file_path.stem}.png"
    plt.savefig(output_file)
    plt.close()

print("All visualizations created successfully.")
print("\nGenerated files:")
for file_path in GRAPH_DIR.glob("*.png"):
    print(file_path.name)