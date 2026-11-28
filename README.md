# EduPredict — Student Academic Risk Prediction

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1.2-000000?logo=flask)
![XGBoost](https://img.shields.io/badge/XGBoost-3.1.3-orange)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Classification-blue)

**EduPredict** is a machine learning-powered web application that identifies students who may be at risk of academic underperformance using their previous grades, study time, past failures and attendance.

The project demonstrates an end-to-end machine learning workflow, from exploratory data analysis and model training to serving predictions through a Flask API and an interactive web interface. Its goal is to support early academic intervention, with potential for future integration into institutional student portals.

## Key features

- Binary academic risk classification: **At-Risk** or **Not At-Risk**.
- Estimated probability of academic risk using a trained XGBoost classifier.
- Interactive web form with five academic and attendance-related inputs.
- REST-style JSON prediction endpoint for application integration.
- Exploratory data analysis, feature engineering and model training notebooks.
- Pretrained model included for local inference without retraining.

## Dataset and problem formulation

The project uses the mathematics dataset (`student-mat.csv`) from the [UCI Student Performance dataset](https://archive.ics.uci.edu/dataset/320/student+performance).

| Attribute | Value |
|---|---:|
| Student records | 395 |
| Original columns | 33 |
| Final model input features | 5 |
| Training samples | 316 |
| Test samples | 79 |
| Train/test split | 80% / 20% |

The target variable, `At_Risk`, is derived from the final grade (`G3`):

- **1 — At-Risk:** final grade below 10.
- **0 — Not At-Risk:** final grade of 10 or above.

The final grade is used to construct the target, not as an input feature.

### Model input features

| Feature | Meaning | Input range |
|---|---|---|
| `G1` | First-period grade | 0–20 |
| `G2` | Second-period grade | 0–20 |
| `studytime` | Weekly study time category | 1–4 |
| `failures` | Past class failures | 0–3 |
| `absences` | Number of absences | 0–100 (web form) |

Study time categories: 1 = less than 2 hours, 2 = 2–5 hours, 3 = 5–10 hours, and 4 = more than 10 hours per week.

## Project workflow

```mermaid
flowchart LR
    A[Student Performance Dataset] --> B[Exploratory Data Analysis]
    B --> C[Target Definition and Feature Selection]
    C --> D[Stratified Train-Test Split]
    D --> E[XGBoost Training]
    E --> F[Model Evaluation]
    F --> G[Saved Model]
    G --> H[Flask Prediction API]
    H --> I[Web Interface]
```

1. Explore student performance patterns, class distribution and feature relationships.
2. Define academic risk from the final grade and select the five input features.
3. Split the data using stratified sampling with a random seed of 42.
4. Train an XGBoost classifier with 200 estimators, learning rate 0.1 and maximum tree depth 4.
5. Evaluate the classifier using accuracy and ROC-AUC.
6. Serialize the trained model with Joblib and serve it through Flask.

The exploratory feature-engineering notebook examines a broader set of features. The final training notebook independently loads the raw dataset and trains on the five unscaled numeric inputs used by the web application.

## Model performance

| Metric | Recorded test result |
|---|---:|
| Accuracy | 91.1% |
| ROC-AUC | 0.975 |

Source: saved outputs in [03_model_training.ipynb](model/03_model_training.ipynb), based on the 79-record held-out test split. These are notebook-reported results, not independently reproduced benchmarks or evidence of performance at other institutions.

## Technology stack

| Component | Technology |
|---|---|
| Programming | Python |
| Data analysis | Pandas, NumPy |
| Machine learning | XGBoost, scikit-learn |
| Visualization | Matplotlib, Seaborn |
| Model serialization | Joblib |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Development | Jupyter Notebook, Git |

## Repository structure

```text
edupredict/
├── app.py
├── requirements.txt
├── data/
│   ├── student-mat.csv
│   ├── X_train.csv
│   ├── X_test.csv
│   ├── y_train.csv
│   └── y_test.csv
├── model/
│   ├── 01_eda.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_model_training.ipynb
│   └── student_risk_model.pkl
└── templates/
    └── index.html
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Tanveer-M-Islam/edupredict.git
cd edupredict
```

### 2. Create a virtual environment

Python 3.12 is a suggested environment for the pinned dependencies.

```bash
python -m venv .venv
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

Enter the five academic inputs and click **Analyze Performance** to view the predicted risk category and risk probability.

## Prediction API

**Endpoint:** `POST /predict`

**Content-Type:** `application/json`

Example request:

```json
{
  "G1": 8,
  "G2": 9,
  "studytime": 2,
  "failures": 1,
  "absences": 8
}
```

Example using curl (macOS/Linux or Git Bash):

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"G1":8,"G2":9,"studytime":2,"failures":1,"absences":8}'
```

The API returns:

| Field | Description |
|---|---|
| `prediction` | 1 for At-Risk; 0 for Not At-Risk |
| `probability` | Estimated probability of the At-Risk class, between 0 and 1 |
| `error` | Error message if prediction fails (instead of the prediction fields) |

The probability refers to the at-risk class, not necessarily the confidence of the predicted class.

## Retraining and exploration

Install the additional notebook dependencies:

```bash
python -m pip install jupyter matplotlib seaborn
cd model
jupyter notebook
```

Open the notebooks:

- [01_eda.ipynb](model/01_eda.ipynb) — exploratory data analysis and visualization.
- [02_feature_engineering.ipynb](model/02_feature_engineering.ipynb) — exploratory preprocessing and train/test CSV exports.
- [03_model_training.ipynb](model/03_model_training.ipynb) — final five-feature XGBoost training, evaluation and model export.

Run the final training notebook from the `model/` directory to regenerate `student_risk_model.pkl`. It reads the original CSV directly, rather than relying on the exploratory CSV exports.

## Practical applications and future scope

EduPredict illustrates how predictive analytics could help educators identify students who may benefit from academic support. Potential extensions include:

- Integration with student management systems and university portals.
- Educator dashboards and personalized intervention recommendations.
- Validation with larger and more diverse institutional datasets.
- Additional evaluation of precision, recall, calibration and subgroup performance.
- Server-side input validation, authentication, privacy safeguards and production deployment.

## Limitations and responsible use

This is an educational prototype. Its dataset is small and represents a specific educational context. Predictions rely partly on first- and second-period grades, so the system is intended for use after those grades become available. The model is not a substitute for educator judgment and should not be used as the sole basis for grading, exclusion or other consequential decisions.

The Flask development server runs in debug mode; disable it and implement appropriate safeguards before any production use. Only load trusted serialized model files.

## Author

Developed by [Tanveer-M-Islam](https://github.com/Tanveer-M-Islam).

