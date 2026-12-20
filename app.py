
from flask import Flask, render_template, request
import joblib
import json
import os
import pandas as pd

app = Flask(__name__)

# =================================
# PROJECT PATHS
# =================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_DIR = os.path.join(BASE_DIR, "models")
CONFIG_DIR = os.path.join(BASE_DIR, "config")
DATA_DIR = os.path.join(BASE_DIR, "data")

# =================================
# LOAD MODELS AND CONFIGURATIONS
# =================================

pass_fail_model = joblib.load(
    os.path.join(MODEL_DIR, "pass_fail_model.pkl")
)

grade_model = joblib.load(
    os.path.join(MODEL_DIR, "grade_model.pkl")
)

with open(os.path.join(CONFIG_DIR, "feature_columns.json")) as f:
    features = json.load(f)

with open(os.path.join(CONFIG_DIR, "input_config.json")) as f:
    input_config = json.load(f)


# =================================
# HOME PAGE
# =================================

@app.route("/")
def home():

    return render_template(
        "index.html",
        categorical_options=input_config["categorical_options"],
        numerical_info=input_config["numerical_info"]
    )


# =================================
# STUDENT PREDICTION
# =================================

@app.route("/predict", methods=["POST"])
def predict():

    try:
        student_data = {}

        # Categorical inputs
        for col in input_config["categorical_options"]:
            student_data[col] = request.form[col]

        # Numerical inputs
        for col in input_config["numerical_info"]:
            student_data[col] = float(request.form[col])

        # Arrange features in training order
        input_df = pd.DataFrame(
            [[student_data[col] for col in features]],
            columns=features
        )

        # Predict Pass / Fail
        pass_prediction = pass_fail_model.predict(input_df)[0]

        # Predict Grade Category
        grade_prediction = grade_model.predict(input_df)[0]

        return render_template(
            "result.html",
            pass_prediction=pass_prediction,
            grade_prediction=grade_prediction
        )

    except Exception as e:
        app.logger.exception("Prediction failed")
        return f"Prediction Error: {str(e)}", 400


# =================================
# ANALYTICS DASHBOARD
# =================================

@app.route("/dashboard")
def dashboard():

    try:
        data_path = os.path.join(
            DATA_DIR,
            "student-mat.csv"
        )

        df = pd.read_csv(data_path, sep=None, engine="python")
        df.columns = df.columns.str.strip()

        # Check required columns
        required_columns = ["G3", "studytime", "sex"]

        for col in required_columns:
            if col not in df.columns:
                raise ValueError(f"Missing column: {col}")

        # Pass / Fail
        df["Pass_Fail"] = df["G3"].apply(
            lambda score: "Pass" if score >= 10 else "Fail"
        )

        # Grade Categories
        def assign_grade(score):

            if score >= 16:
                return "A"
            elif score >= 14:
                return "B"
            elif score >= 12:
                return "C"
            elif score >= 10:
                return "D"

            return "F"

        df["Grade_Category"] = df["G3"].apply(assign_grade)

        # KPI Calculations
        total_students = len(df)

        pass_count = int(
            (df["Pass_Fail"] == "Pass").sum()
        )

        fail_count = int(
            (df["Pass_Fail"] == "Fail").sum()
        )

        pass_rate = round(
            pass_count / total_students * 100, 1
        ) if total_students else 0

        fail_rate = round(
            fail_count / total_students * 100, 1
        ) if total_students else 0

        average_grade = round(df["G3"].mean(), 2)

        # Grade Distribution
        grade_counts = (
            df["Grade_Category"]
            .value_counts()
            .reindex(["A", "B", "C", "D", "F"], fill_value=0)
            .to_dict()
        )

        # Average Grade by Study Time
        study_time = (
            df.groupby("studytime")["G3"]
            .mean()
            .round(2)
            .to_dict()
        )

        # Gender Distribution
        gender_counts = (
            df["sex"]
            .value_counts()
            .to_dict()
        )

        return render_template(
            "dashboard.html",
            total_students=total_students,
            pass_count=pass_count,
            fail_count=fail_count,
            pass_rate=pass_rate,
            fail_rate=fail_rate,
            average_grade=average_grade,
            grade_counts=grade_counts,
            study_time=study_time,
            gender_counts=gender_counts
        )

    except Exception as e:
        app.logger.exception("Dashboard failed")
        return f"Dashboard Error: {str(e)}", 500


# =================================
# MODEL PERFORMANCE
# =================================

@app.route("/model-performance")
def model_performance():

    try:
        results_path = os.path.join(
            BASE_DIR,
            "model_comparison_results.csv"
        )

        results_df = pd.read_csv(results_path)

        # Round metrics
        results_df = results_df.round(3)

        pass_results = results_df[
            results_df["Task"] == "Pass/Fail Prediction"
        ]

        grade_results = results_df[
            results_df["Task"] == "Grade Prediction"
        ]

        return render_template(
            "model_performance.html",
            results=results_df.to_dict(orient="records"),
            pass_results=pass_results.to_dict(orient="records"),
            grade_results=grade_results.to_dict(orient="records")
        )

    except Exception as e:
        app.logger.exception("Model performance page failed")
        return f"Model Performance Error: {str(e)}", 500


# =================================
# RUN APPLICATION
# =================================

if __name__ == "__main__":
    app.run(debug=True)
