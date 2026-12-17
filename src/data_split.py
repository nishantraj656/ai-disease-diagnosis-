
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset paths
INPUT_PATH = (
    BASE_DIR / "dataset" / "processed"
    / "disease_prediction_model_ready.csv"
)

OUTPUT_DIR = BASE_DIR / "dataset" / "processed"

# Load dataset
df = pd.read_csv(INPUT_PATH)

# Separate input and output
X = df.drop(columns=["diseases"])
y = df["diseases"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Save training dataset
train_data = X_train.copy()
train_data["diseases"] = y_train

train_data.to_csv(
    OUTPUT_DIR / "train_data.csv",
    index=False
)

# Save testing dataset
test_data = X_test.copy()
test_data["diseases"] = y_test

test_data.to_csv(
    OUTPUT_DIR / "test_data.csv",
    index=False
)

# Display results
print("Total records:", len(df))
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("Training classes:", y_train.nunique())
print("Testing classes:", y_test.nunique())

print("\nTrain-test split completed!")
