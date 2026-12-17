import pandas as pd
import joblib
from pathlib import Path
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC

#Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "dataset" / "processed"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

#Load training data
train_df = pd.read_csv(DATA_DIR / "train_data.csv")

# Separate features and target
X_train = train_df.drop(columns=["diseases"])
y_train = train_df["diseases"]

#Define machine learning models
models = {
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier( n_estimators=100, random_state=42, n_jobs=-1),
    "GaussianNB": GaussianNB(),
    "SVC": SVC(kernel="linear")
}

#Train and save models
for name, model in models.items():
    print(f"\nTraining {name}...")
    model.fit(X_train, y_train)
    filename = name.lower().replace(" ", "_")+".pkl"
    joblib.dump(model, MODEL_DIR / filename)
    print(f"{name} training completed.")
    print(f"{name} model saved as {filename}.")
    
print("\nAll models have been trained and saved.")

