
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "dataset" / "raw" / "Disease and symptoms dataset.csv"
OUTPUT_PATH = BASE_DIR / "dataset" / "processed" / "disease_prediction_final.csv"

# Load original dataset
df = pd.read_csv(RAW_PATH)

print("========== DATA CLEANING ==========")

# Step 1: Select top 37 diseases
top_37 = df["diseases"].value_counts().head(37).index
filtered_df = df[df["diseases"].isin(top_37)].copy()

print("Selected records:", len(filtered_df))
print("Selected diseases:", filtered_df["diseases"].nunique())

# Step 2: Remove exact duplicate rows
filtered_df = filtered_df.drop_duplicates().copy()

# Step 3: Identify symptom columns
symptom_columns = [
    col for col in filtered_df.columns
    if col != "diseases"
]

# Step 4: Identify conflicting symptom patterns
conflict_mask = (
    filtered_df.groupby(
        symptom_columns,
        dropna=False
    )["diseases"]
    .transform("nunique") > 1
)

# Step 5: Remove conflicting patterns
clean_df = filtered_df.loc[~conflict_mask].copy()

# Step 6: Display results
print("Conflicting records removed:", conflict_mask.sum())
print("Final records:", len(clean_df))
print("Final diseases:", clean_df["diseases"].nunique())

print("\nDisease-wise record count:")
print(clean_df["diseases"].value_counts())

# Step 7: Save cleaned dataset
clean_df.to_csv(OUTPUT_PATH, index=False)

print("\nCleaned dataset saved successfully!")
print("File:", OUTPUT_PATH)
