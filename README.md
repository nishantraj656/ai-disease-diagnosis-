# 🏥 AI Disease Diagnosis System

An AI-powered Disease Diagnosis System that uses Machine Learning to predict possible diseases based on user-provided symptoms.

The project combines data analysis, data preprocessing, feature engineering, machine learning model training, and an interactive frontend to provide preliminary disease predictions.

> **Medical Disclaimer:** This system is developed for educational and research purposes. Its predictions are not medical diagnoses and must not replace consultation with qualified healthcare professionals.

---

## 🚀 Project Overview

The AI Disease Diagnosis System is designed to analyze patient symptoms and predict potential diseases using machine learning classification algorithms.

The system follows a complete machine learning workflow, starting from dataset analysis and preprocessing to model training, evaluation, and prediction.

### Key Features

- Symptom-based disease prediction.
- Multi-class disease classification.
- Analysis of 37 selected diseases.
- Automated dataset cleaning.
- Identification of conflicting symptom combinations.
- Feature engineering and selection.
- Machine learning model training.
- Model performance evaluation.
- Classification reports.
- Confusion matrix visualization.
- Interactive React frontend.
- Python-based backend architecture.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Backend | Python |
| Frontend | React |
| Frontend Language | TypeScript |
| Styling | CSS |
| Data Visualization | Matplotlib, Seaborn |
| Model Storage | Pickle |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

```text
ai-disease-diagnosis/
│
├── backend/
│   └── Backend application files
│
├── frontend/
│   └── React frontend application
│
├── dataset/
│   └── Original and processed datasets
│
├── models/
│   └── Trained machine learning models
│
├── graphs/
│   └── Generated visualization graphs
│
├── reports/
│   └── Model evaluation and analysis reports
│
├── src/
│   ├── __init__.py
│   ├── data_analysis.py
│   ├── data_cleaning.py
│   ├── data_split.py
│   ├── feature_engineering.py
│   ├── model_evaluation.py
│   ├── model_training.py
│   └── visualization.py
│
├── app.py
├── disease_analysis.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset Information

The project uses a disease and symptoms dataset containing multiple disease categories and symptom features.

### Dataset Statistics

| Parameter | Value |
|---|---:|
| Original Records | 246,945 |
| Original Columns | 378 |
| Original Diseases | 773 |
| Selected Diseases | 37 |
| Records After Disease Selection | 44,748 |
| Conflicting Records Removed | 1,726 |
| Final Records | 43,022 |
| Final Features | 171 |

*Statistics represent the previously recorded dataset processing results.*

### Dataset Preprocessing

The dataset preprocessing pipeline includes:

1. Loading the original disease and symptoms dataset.
2. Identifying the 37 most frequent diseases.
3. Filtering records belonging to the selected diseases.
4. Identifying identical symptom combinations with multiple disease labels.
5. Removing records associated with conflicting disease labels.
6. Analyzing symptom frequency.
7. Identifying constant features.
8. Calculating the number of symptoms per record.
9. Saving the final processed dataset.

---

## 🧹 Data Analysis and Cleaning

The project includes dedicated modules for dataset preparation.

| Module | Description |
|---|---|
| `data_analysis.py` | Exploratory data analysis |
| `data_cleaning.py` | Data cleaning and preprocessing |
| `disease_analysis.py` | Disease selection and conflicting record analysis |
| `feature_engineering.py` | Feature preparation and transformation |
| `data_split.py` | Training and testing dataset separation |

### Feature Analysis

The system performs:

- Total symptom feature calculation.
- Constant feature identification.
- Symptom frequency analysis.
- Top 20 most frequent symptom identification.
- Minimum symptoms per record.
- Maximum symptoms per record.
- Average symptoms per record.

---

## 🧠 Machine Learning Pipeline

The project follows this machine learning workflow:

```text
          Original Dataset
                 |
                 v
          Dataset Analysis
                 |
                 v
           Data Cleaning
                 |
                 v
         Disease Selection
                 |
                 v
        Conflict Removal
                 |
                 v
        Feature Engineering
                 |
                 v
           Data Splitting
                 |
                 v
          Model Training
                 |
                 v
         Model Evaluation
                 |
                 v
        Disease Prediction
```

### Model Development

Machine learning models are developed using Scikit-learn.

The model training pipeline is responsible for:

- Preparing input features.
- Separating features and target labels.
- Splitting training and testing data.
- Training classification algorithms.
- Comparing model performance.
- Saving trained models.

The final selected model and its performance metrics should be documented after model evaluation.

---

## 📈 Model Evaluation

The system includes model evaluation using the following metrics:

| Metric | Purpose |
|---|---|
| Accuracy | Overall prediction correctness |
| Precision | Correctness of positive predictions |
| Recall | Ability to identify actual disease classes |
| F1-Score | Balance between precision and recall |
| Confusion Matrix | Classification performance across disease classes |
| Classification Report | Detailed class-wise evaluation |

### Visualization

The project generates visual reports and graphs to understand model performance and dataset characteristics.

Visualization files are stored in the `graphs/` directory, while reports are stored in the `reports/` directory.

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure the following are installed:

- Python 3.10 or later
- Node.js and npm
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/nishantraj656/ai-disease-diagnosis-.git
```

### 2. Navigate to Project Directory

```bash
cd ai-disease-diagnosis-
```

### 3. Create a Python Virtual Environment

Windows PowerShell:

```powershell
python -m venv venv
```

### 4. Activate Virtual Environment

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Python Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 6. Run Disease Dataset Analysis

```powershell
python disease_analysis.py
```

### 7. Run Machine Learning Training

The training module can be executed using:

```powershell
python -m src.model_training
```

### 8. Start the Backend

Backend startup instructions depend on the actual application entry point and framework configured inside the `backend/` directory.

### 9. Start the Frontend

```powershell
cd frontend
npm install
npm run dev
```

---

## 📁 Generated Files

The project generates the following types of files during processing:

| File | Description |
|---|---|
| `disease_prediction_final.csv` | Cleaned disease dataset |
| `symptom_frequency.csv` | Symptom frequency report |
| `constant_features.csv` | Constant feature report |
| Model files | Trained machine learning models |
| Graph files | Dataset and model visualizations |
| Evaluation reports | Classification performance results |

---

## 🔒 Model and Dataset Management

Large trained model files may exceed GitHub's standard file size limit.

For this reason:

- Large `.pkl` files should not be committed directly to Git.
- Virtual environments should be excluded from version control.
- Sensitive configuration files should not be uploaded.
- Model artifacts should be stored separately or managed through Git LFS when appropriate.

Example `.gitignore`:

```gitignore
# Python
venv/
__pycache__/
*.py[cod]

# Environment
.env
.env.*

# Machine Learning Models
models/*.pkl
models/*.joblib

# Jupyter
.ipynb_checkpoints/

# Frontend
frontend/node_modules/
frontend/dist/

# IDE
.vscode/

# OS
.DS_Store
Thumbs.db
```

---

## 🔮 Future Enhancements

Planned improvements include:

- Advanced disease classification algorithms.
- Improved prediction accuracy.
- Top-N disease prediction.
- Symptom severity analysis.
- User authentication and authorization.
- Patient prediction history.
- Medical report generation.
- Doctor consultation integration.
- Responsive mobile interface.
- Cloud deployment.
- Model monitoring and performance tracking.

---

## ⚠️ Medical Disclaimer

This application is an experimental machine learning project.

It does not provide clinically validated diagnoses, medical treatment recommendations, or emergency medical services.

Always consult a qualified medical professional for diagnosis and treatment.

---

## 👨‍💻 Developer

**GitHub:** [nishantraj656](https://github.com/nishantraj656)

**Project Repository:** [AI Disease Diagnosis System](https://github.com/nishantraj656/ai-disease-diagnosis-)

---

## 📜 License

No open-source license has been specified yet. All rights and usage permissions remain subject to the repository owner's terms until a license is added.

---

<p align="center">
  <b>AI Disease Diagnosis System</b><br>
  Machine Learning Based Preliminary Disease Prediction
</p>
