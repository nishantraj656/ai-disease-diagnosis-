import pandas as pd
import joblib

from pathlib import Path
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix)

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "dataset" / "processed"
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load test dataset
test_df = pd.read_csv(DATA_DIR / "test_data.csv")

# Separate features and target
X_test = test_df.drop(columns=["diseases"])
y_test = test_df["diseases"]

#Model files
model_files = {
    "Decision Tree" : "decision_tree.pkl",
    "Random Forest" : "random_forest.pkl",
    "GaussianNB" : "gaussiannb.pkl",
    "SVC" : "svc.pkl"
}

results = []

#Evaluate each model
for name, filename in model_files.items():
    print(f"\nEvaluating {name}...")
    model = joblib.load(MODEL_DIR / filename)
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average="weighted", zero_division=0)
    recall = recall_score(y_test, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    })

    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")

    #Save confusion matrix
    cm = confusion_matrix(y_test, y_pred, labels=model.classes_)

    cm_df = pd.DataFrame(cm,
                         index=model.classes_,
                         columns=model.classes_)

    cm_df.to_csv(REPORT_DIR / f"{filename.replace('.pkl', '_confusion_matrix.csv')}")

    #Save classification report
    report = classification_report(y_test, y_pred, zero_division=0)

    report_path = REPORT_DIR / f"{filename.replace('.pkl', '_classification_report.txt')}"
    with open(report_path, "w") as f:
        f.write(report)

    #Save comparison results
    results_df = pd.DataFrame(results)
    results_df.to_csv(REPORT_DIR / "model_comparison.csv", index=False)

    print("\n=============== MODEL COMPARISON ===============")
    print(results_df.to_string(index=False))
    print("\nModel evaluation completed successfully.")