
import pandas as pd

# Load original dataset
df = pd.read_csv("data/Disease and symptoms dataset.csv")

# Select top 37 diseases
top_37 = df["diseases"].value_counts().head(37).index
filtered_df = df[df["diseases"].isin(top_37)].copy()

# Identify symptom columns
symptom_columns = [
    col for col in filtered_df.columns
    if col != "diseases"
]

# Find symptom combinations having multiple disease labels
grouped = filtered_df.groupby(
    symptom_columns,
    dropna=False
)["diseases"]

conflict_patterns = grouped.transform("nunique") > 1

# Remove all records belonging to conflicting patterns
final_df = filtered_df.loc[~conflict_patterns].copy()

print("Original selected records:", len(filtered_df))
print("Conflicting records removed:", conflict_patterns.sum())
print("Final records:", len(final_df))
print("Final diseases:", final_df["diseases"].nunique())

print("\nDisease-wise final records:")
print(final_df["diseases"].value_counts())

# Save final dataset
final_df.to_csv(
    "disease_prediction_final.csv",
    index=False
)

print("\nFinal dataset saved successfully!")

# Load cleaned dataset
df = pd.read_csv("disease_prediction_final.csv")

# Separate symptom columns
symptom_columns = [
    col for col in df.columns if col != "diseases"
]

X = df[symptom_columns]

# 1. Find constant features
constant_features = [
    col for col in X.columns
    if X[col].nunique() <= 1
]

# 2. Count symptom frequency
symptom_frequency = X.sum().sort_values(ascending=False)

# 3. Count symptoms in each record
symptoms_per_record = X.sum(axis=1)

print("Total symptom features:", len(symptom_columns))
print("Constant features:", len(constant_features))
print("\nConstant feature names:")
print(constant_features)

print("\nTop 20 most frequent symptoms:")
print(symptom_frequency.head(20))

print("\nSymptoms per record:")
print("Minimum:", symptoms_per_record.min())
print("Maximum:", symptoms_per_record.max())
print("Average:", round(symptoms_per_record.mean(), 2))

# Save reports
symptom_frequency.to_csv("symptom_frequency.csv")
pd.Series(constant_features).to_csv(
    "constant_features.csv", index=False
)

print("\nFeature analysis completed!")

