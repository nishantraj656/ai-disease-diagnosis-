
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = (
    BASE_DIR / "dataset" / "processed"
    / "disease_prediction_final.csv"
)

OUTPUT_PATH = (
    BASE_DIR / "dataset" / "processed"
    / "disease_prediction_model_ready.csv"
)

print("========== FEATURE ENGINEERING ==========")

# Load cleaned dataset
df = pd.read_csv(INPUT_PATH)

# Separate input features and target
X = df.drop(columns=["diseases"])
y = df["diseases"]

print("Original features:", X.shape[1])

# Identify constant features
constant_features = [
    col for col in X.columns
    if X[col].nunique(dropna=False) <= 1
]

# Remove constant features
X_clean = X.drop(columns=constant_features)

print("Removed constant features:", len(constant_features))
print("Remaining features:", X_clean.shape[1])

# Check missing values
print("Missing values:", X_clean.isnull().sum().sum())

# Check feature values
unique_values = sorted(pd.unique(X_clean.to_numpy().flatten()).tolist())
print("Unique feature values:", unique_values)

# Validate binary feature values
if not set(unique_values).issubset({0, 1}):
    raise ValueError("Features contain values other than 0 and 1")

# Combine features and target
model_data = X_clean.copy()
model_data["diseases"] = y.values

# Save model-ready dataset
model_data.to_csv(OUTPUT_PATH, index=False)

print("\nFinal dataset shape:", model_data.shape)
print("Target classes:", y.nunique())
print("\nModel-ready dataset saved successfully!")
print(OUTPUT_PATH)
