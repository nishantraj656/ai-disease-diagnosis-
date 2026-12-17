
import pandas as pd
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATASET_PATH = BASE_DIR / "dataset" / "raw" / "Disease and symptoms dataset.csv"

# Load dataset
df = pd.read_csv(DATASET_PATH)

print("========== DATASET ANALYSIS ==========")

print("Total Records:", df.shape[0])
print("Total Columns:", df.shape[1])

# Disease analysis
disease_counts = df["diseases"].value_counts()

print("Total Diseases:", df["diseases"].nunique())

print("\nTop 20 Diseases:")
print(disease_counts.head(20))

# Save disease frequency report
REPORT_PATH = BASE_DIR / "reports" / "disease_frequency.csv"
disease_counts.to_csv(REPORT_PATH)

print("\nReport saved successfully!")
