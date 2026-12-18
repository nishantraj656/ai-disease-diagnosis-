from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, field_validator, ConfigDict
from fastapi.responses import PlainTextResponse

from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from slowapi import _rate_limit_exceeded_handler
import logging

logger = logging.getLogger(__name__)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "svc.pkl"

# Load trained SVM model safely
if not MODEL_PATH.is_file():
    raise RuntimeError("Trained SVM model file is missing.")

try:
    model = joblib.load(MODEL_PATH)

    if not hasattr(model, "predict"):
        raise ValueError("Loaded model does not support prediction.")

    if not hasattr(model, "feature_names_in_"):
        raise ValueError("Model feature names are missing.")

    FEATURE_NAMES = list(model.feature_names_in_)

    if len(FEATURE_NAMES) != 171:
        raise ValueError("Unexpected number of model features.")

except Exception:
    logging.exception("Failed to load the trained SVM model.")
    raise RuntimeError("Unable to initialize the prediction model.")

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(
    title="AI Disease Prediction API",
    description="Educational disease prediction project",
    version="1.0.0"
)
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)
app.add_middleware(SlowAPIMiddleware)

# Allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173",
        "http://localhost:4173",],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)



class PredictionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    symptoms: list[str] = Field(
        min_length=1,
        max_length=171
    )

    @field_validator("symptoms")
    @classmethod
    def validate_symptoms(cls, symptoms):
        cleaned = []

        for symptom in symptoms:
            if not isinstance(symptom, str):
                raise ValueError("Each symptom must be a string")

            symptom = symptom.strip()

            if not symptom:
                raise ValueError(
                    "Symptoms cannot be empty or contain only spaces"
                )

            cleaned.append(symptom)

        return cleaned


@app.get("/")
def home():
    return {
        "message": "AI Disease Prediction API is running"
    }


@app.get("/api/symptoms")
def get_symptoms():
    return {
        "total_symptoms": len(FEATURE_NAMES),
        "symptoms": FEATURE_NAMES
    }


@app.post("/api/predict")
@limiter.limit("10/minute")
def predict_disease(
    request: Request,
    prediction: PredictionRequest
):
    selected = set(prediction.symptoms)

    unknown = selected - set(FEATURE_NAMES)

    if unknown:
        raise HTTPException(
            status_code=400,
            detail={
                "error": "Unknown symptoms",
                "unknown_symptoms": sorted(unknown)
            }
        )

    input_data = pd.DataFrame(
        [[1 if symptom in selected else 0
          for symptom in FEATURE_NAMES]],
        columns=FEATURE_NAMES
    )

    predicted = model.predict(input_data)[0]

    return {
        "predicted_disease": str(predicted),
        "selected_symptoms": sorted(selected),
        "model": "Support Vector Machine"
    }



# Model Performance Report Path
REPORT_PATH = BASE_DIR / "reports" / "model_comparison.csv"


@app.get("/api/model-performance")
def get_model_performance():

    try:
        if not REPORT_PATH.exists():
            raise HTTPException(
                status_code=404,
                detail="Model comparison report not found"
            )

        results = pd.read_csv(REPORT_PATH)

        required_columns = [
            "Model",
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"
        ]

        missing_columns = [
            column for column in required_columns
            if column not in results.columns
        ]

        if missing_columns:
            raise HTTPException(
                status_code=500,
                detail=f"Missing columns: {missing_columns}"
            )

        results = results[required_columns].copy()

        # Convert NumPy values into normal Python values
        records = results.to_dict(orient="records")

        return {
            "total_models": len(records),
            "metrics": records
        }

    except HTTPException:
        raise

    except Exception:
        logger.exception("Internal API error")

        raise HTTPException(
            status_code=500,
            detail="An internal server error occurred."
        )



# Reports Directory
REPORTS_DIR = BASE_DIR / "reports"

# Available report files
REPORT_FILES = {
    "decision_tree": {
        "classification": "decision_tree_classification_report.txt",
        "confusion_matrix": "decision_tree_confusion_matrix.csv"
    },
    "random_forest": {
        "classification": "random_forest_classification_report.txt",
        "confusion_matrix": "random_forest_confusion_matrix.csv"
    },
    "gaussiannb": {
        "classification": "gaussiannb_classification_report.txt",
        "confusion_matrix": "gaussiannb_confusion_matrix.csv"
    },
    "svc": {
        "classification": "svc_classification_report.txt",
        "confusion_matrix": "svc_confusion_matrix.csv"
    }
}


@app.get("/api/reports")
def get_reports():
    available_reports = []

    for model_name, files in REPORT_FILES.items():
        available_reports.append({
            "model": model_name,
            "classification_report": (
                REPORTS_DIR / files["classification"]
            ).exists(),
            "confusion_matrix": (
                REPORTS_DIR / files["confusion_matrix"]
            ).exists()
        })

    return {
        "total_models": len(available_reports),
        "reports": available_reports
    }


@app.get("/api/reports/{model_name}/{report_type}")
def download_report(model_name: str, report_type: str):

    model_name = model_name.lower()

    if model_name not in REPORT_FILES:
        raise HTTPException(
            status_code=404,
            detail="Model report not found"
        )

    if report_type not in ["classification", "confusion_matrix"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid report type"
        )

    filename = REPORT_FILES[model_name][report_type]
    file_path = REPORTS_DIR / filename

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Report file does not exist"
        )

    return FileResponse(
        path=file_path,
        filename=filename
    )

@app.get("/api/confusion-matrix/{model_name}")
def get_confusion_matrix(model_name: str):
    model_name = model_name.lower()

    if model_name not in REPORT_FILES:
        raise HTTPException(status_code=404, detail="Model not found")

    filename = REPORT_FILES[model_name]["confusion_matrix"]
    file_path = REPORTS_DIR / filename

    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Confusion matrix not found")

    try:
        matrix = pd.read_csv(file_path, index_col=0)

        return {
            "model": model_name,
            "labels": matrix.index.tolist(),
            "matrix": matrix.values.tolist()
        }

    except Exception:
        logger.exception("Internal API error")

        raise HTTPException(
            status_code=500,
            detail="An internal server error occurred."
        )


@app.get(
    "/api/classification-report/{model_name}",
    response_class=PlainTextResponse
)
def get_classification_report(model_name: str):
    model_name = model_name.lower()

    if model_name not in REPORT_FILES:
        raise HTTPException(status_code=404, detail="Model not found")

    filename = REPORT_FILES[model_name]["classification"]
    file_path = REPORTS_DIR / filename

    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Report not found")

    return file_path.read_text(encoding="utf-8")

