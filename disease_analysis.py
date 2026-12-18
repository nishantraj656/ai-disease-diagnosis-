
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "data" / "Disease and symptoms dataset.csv"
OUTPUT_DIR = BASE_DIR / "dataset" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_dataset():
    """Load original dataset."""
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    return pd.read_csv(DATASET_PATH)


def select_top_diseases(df, n=37):
    """Select the top N diseases."""
    top_diseases = df["diseases"].value_counts().head(n).index

    filtered_df = df[df["diseases"].isin(top_diseases)].copy()

    return filtered_df


def remove_conflicting_records(df):
    """Remove symptom combinations associated with multiple diseases."""

    symptom_columns = [
        col for col in df.columns if col != "diseases"
    ]

    grouped = df.groupby(
        symptom_columns,
        dropna=False
    )["diseases"]

    conflict_patterns = grouped.transform("nunique") > 1

    final_df = df.loc[~conflict_patterns].copy()

    return final_df, int(conflict_patterns.sum())


def analyze_features(df):
    """Analyze symptom features."""

    symptom_columns = [
        col for col in df.columns if col != "diseases"
    ]

    X = df[symptom_columns]

    constant_features = [
        col for col in X.columns
        if X[col].nunique() <= 1
    ]

    symptom_frequency = X.sum().sort_values(
        ascending=False
    )

    symptoms_per_record = X.sum(axis=1)

    return {
        "total_features": len(symptom_columns),
        "constant_features": constant_features,
        "symptom_frequency": symptom_frequency,
        "minimum_symptoms": int(symptoms_per_record.min()),
        "maximum_symptoms": int(symptoms_per_record.max()),
        "average_symptoms": round(
            symptoms_per_record.mean(), 2
        )
    }


def save_reports(df, analysis):
    """Save processed dataset and feature reports."""

    df.to_csv(
        OUTPUT_DIR / "disease_prediction_final.csv",
        index=False
    )

    analysis["symptom_frequency"].to_csv(
        OUTPUT_DIR / "symptom_frequency.csv"
    )

    pd.Series(
        analysis["constant_features"]
    ).to_csv(
        OUTPUT_DIR / "constant_features.csv",
        index=False
    )


def main():

    print("=" * 50)
    print("DISEASE DATASET ANALYSIS")
    print("=" * 50)

    df = load_dataset()

    print("Original records:", len(df))
    print("Original diseases:", df["diseases"].nunique())
    print("Original columns:", len(df.columns))

    filtered_df = select_top_diseases(df)

    final_df, conflicts_removed = remove_conflicting_records(
        filtered_df
    )

    print("\nDATA CLEANING RESULTS")
    print("-" * 40)

    print("Selected records:", len(filtered_df))
    print("Conflicting records removed:", conflicts_removed)
    print("Final records:", len(final_df))
    print("Final diseases:", final_df["diseases"].nunique())

    print("\nDisease-wise final records:")
    print(final_df["diseases"].value_counts())

    analysis = analyze_features(final_df)

    print("\nFEATURE ANALYSIS")
    print("-" * 40)

    print("Total symptom features:", analysis["total_features"])
    print("Constant features:", len(analysis["constant_features"]))

    print("\nTop 20 symptoms:")
    print(analysis["symptom_frequency"].head(20))

    print("\nSymptoms per record:")
    print("Minimum:", analysis["minimum_symptoms"])
    print("Maximum:", analysis["maximum_symptoms"])
    print("Average:", analysis["average_symptoms"])

    save_reports(final_df, analysis)

    print("\nAll reports saved successfully!")


if __name__ == "__main__":
    main()
