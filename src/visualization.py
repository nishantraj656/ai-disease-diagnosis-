import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

#Project directories
BASE_DIR = Path(__file__).resolve().parent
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

