
from flask import Flask, render_template, request
import joblib
import json
import os
import pandas as pd

app = Flask(__name__)

# =========================================
# PROJECT PATHS
# =========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_DIR = os.path.join(BASE_DIR, "models")
CONFIG_DIR = os.path.join(BASE_DIR, "config")
DATA_DIR = os.path.join(BASE_DIR, "data")

RESULTS_PATH = os.path.join(
    BASE_DIR,
    "model_comparison_results.csv"
)


# =========================================
# LOAD MODELS
# =========================================

pass_fail_model = joblib.load(
    os.path.join(MODEL_DIR, "pass_fail_model.pkl")
)

grade_model = joblib.load(
    os.path.join(MODEL_DIR, "grade_model.pkl")
)


# =========================================
# LOAD CONFIGURATIONS
# =========================================

with open(
    os.path.join(CONFIG_DIR, "feature_columns.json"),
    encoding="utf-8"
) as f:
    features = json.load(f)

with open(
    os.path.join(CONFIG_DIR, "input_config.json"),
    encoding="utf-8"
) as f:
    input_config = json.load(f)


# =========================================
# HOME PAGE
# =========================================

@app.route("/")
def home():

    return render_template(
        "index.html",
        categorical_options=input_config["categorical_options"],
        numerical_info=input_config["numerical_info"]
    )


# =========================================
# STUDENT PERFORMANCE PREDICTION
# =========================================

@app.route("/predict", methods=["POST"])
def predict():

    try:
        student_data = {}

        # Get categorical inputs
        for col in input_config["categorical_options"]:
            student_data[col] = request.form[col]

        # Get numerical inputs
        for col in input_config["numerical_info"]:
            student_data[col] = float(request.form[col])

        # Arrange features in training order
        input_df = pd.DataFrame(
            [[student_data[col] for col in features]],
            columns=features
        )

        # Pass / Fail Prediction
        pass_prediction = pass_fail_model.predict(input_df)[0]

        # Grade Category Prediction
        grade_prediction = grade_model.predict(input_df)[0]

        return render_template(
            "result.html",
            pass_prediction=pass_prediction,
            grade_prediction=grade_prediction
        )

    except Exception as e:
        app.logger.exception("Prediction failed")

        return f"Prediction Error: {str(e)}", 400


# =========================================
# ANALYTICS DASHBOARD
# =========================================

@app.route("/dashboard")
def dashboard():

    try:
        # Load dataset
        data_path = os.path.join(
            DATA_DIR,
            "student-mat.csv"
        )

        df = pd.read_csv(
            data_path,
            sep=None,
            engine="python"
        )

        df.columns = df.columns.str.strip()

        # Validate required columns
        required_columns = [
            "G3",
            "studytime",
            "sex"
        ]

        for col in required_columns:
            if col not in df.columns:
                raise ValueError(
                    f"Missing required dataset column: {col}"
                )

        # =================================
        # PASS / FAIL
        # =================================

        df["Pass_Fail"] = df["G3"].apply(
            lambda score: "Pass" if score >= 10 else "Fail"
        )

        # =================================
        # GRADE CATEGORIES
        # =================================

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

        df["Grade_Category"] = df["G3"].apply(
            assign_grade
        )

        # =================================
        # KPI CALCULATIONS
        # =================================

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

        average_grade = round(
            df["G3"].mean(), 2
        )

        # =================================
        # GRADE DISTRIBUTION
        # =================================

        grade_counts = (
            df["Grade_Category"]
            .value_counts()
            .reindex(
                ["A", "B", "C", "D", "F"],
                fill_value=0
            )
            .to_dict()
        )

        # =================================
        # STUDY TIME ANALYSIS
        # =================================

        study_time = (
            df.groupby("studytime")["G3"]
            .mean()
            .round(2)
            .to_dict()
        )

        # =================================
        # GENDER DISTRIBUTION
        # =================================

        gender_counts = (
            df["sex"]
            .value_counts()
            .to_dict()
        )

        # =================================
        # KEY INSIGHTS
        # =================================

        most_common_grade = max(
            grade_counts,
            key=grade_counts.get
        )

        most_common_grade_count = int(
            grade_counts[most_common_grade]
        )

        highest_study_level = max(
            study_time,
            key=study_time.get
        )

        highest_study_grade = study_time[
            highest_study_level
        ]

        
        # =================================
        # BEST MODEL ACCURACY
        # =================================

        results_df = pd.read_csv(RESULTS_PATH)

        # Find Pass/Fail model results
        pass_results = results_df[
            results_df["Task"] == "Pass/Fail Prediction"
        ].copy()

        if pass_results.empty:
            raise ValueError(
                "No Pass/Fail Prediction results found."
            )

        # Find model with highest accuracy
        best_model = pass_results.loc[
            pass_results["Test Accuracy"].idxmax()
        ]

        best_accuracy = float(
            best_model["Test Accuracy"]
        )

        # Support decimal or percentage accuracy
        if best_accuracy <= 1:
            best_accuracy *= 100

        best_accuracy = round(best_accuracy, 1)

        best_model_name = str(
            best_model["Model"]
        )
        key_insights = [
                    {
                        "title": "Student Pass Rate",
                        "value": f"{pass_rate}%",
                        "description": (
                            f"{pass_count} out of {total_students} "
                            "students passed."
                        )
                    },
                    {
                        "title": "Most Common Grade",
                        "value": most_common_grade,
                        "description": (
                            f"{most_common_grade_count} students "
                            f"received grade {most_common_grade}."
                        )
                    },
                    {
                        "title": "Study Time Analysis",
                        "value": f"Level {highest_study_level}",
                        "description": (
                            f"Highest average grade: "
                            f"{highest_study_grade}/20."
                        )
                    },
                    {
                        "title": "Best Prediction Model",
                        "value": best_model_name,
                        "description": (
                            f"Test accuracy: {best_accuracy}%."
                        )
                    }
                ]
        
        # Number of input features
        feature_count = len(features)

        # =================================
        # RENDER DASHBOARD
        # =================================

        return render_template(
            "dashboard.html",

            # Main KPIs
            total_students=total_students,
            pass_count=pass_count,
            fail_count=fail_count,
            pass_rate=pass_rate,
            fail_rate=fail_rate,
            average_grade=average_grade,
            key_insights=key_insights,

            # Model KPIs
            best_accuracy=best_accuracy,
            best_model_name=best_model_name,
            feature_count=feature_count,

            # Chart data
            grade_counts=grade_counts,
            study_time=study_time,
            gender_counts=gender_counts
        )

    except Exception as e:
        app.logger.exception("Dashboard failed")

        return f"Dashboard Error: {str(e)}", 500

# =========================================
# DATA ANALYSIS PAGE
# =========================================

@app.route("/data-analysis")
def data_analysis():

    try:
        # Load dataset
        data_path = os.path.join(
            DATA_DIR,
            "student-mat.csv"
        )

        df = pd.read_csv(
            data_path,
            sep=None,
            engine="python"
        )

        df.columns = df.columns.str.strip()

        # Validate important columns
        required_columns = [
            "age",
            "sex",
            "G1",
            "G2",
            "G3",
            "studytime",
            "absences"
        ]

        for col in required_columns:
            if col not in df.columns:
                raise ValueError(
                    f"Missing required column: {col}"
                )

        # =================================
        # GENERAL STATISTICS
        # =================================

        total_students = len(df)

        average_age = round(
            df["age"].mean(), 1
        )

        average_g1 = round(
            df["G1"].mean(), 2
        )

        average_g2 = round(
            df["G2"].mean(), 2
        )

        average_g3 = round(
            df["G3"].mean(), 2
        )

        average_absences = round(
            df["absences"].mean(), 1
        )

        # =================================
        # GENDER DISTRIBUTION
        # =================================

        gender_counts = (
            df["sex"]
            .value_counts()
            .to_dict()
        )

        # =================================
        # AGE DISTRIBUTION
        # =================================

        age_counts = (
            df["age"]
            .value_counts()
            .sort_index()
            .to_dict()
        )

        # =================================
        # GRADE PROGRESSION
        # =================================

        grade_progression = {
            "labels": ["G1", "G2", "G3"],
            "values": [
                average_g1,
                average_g2,
                average_g3
            ]
        }

        # =================================
        # STUDY TIME ANALYSIS
        # =================================

        study_analysis = (
            df.groupby("studytime")["G3"]
            .mean()
            .round(2)
            .to_dict()
        )

        # =================================
        # PASS / FAIL DISTRIBUTION
        # =================================

        pass_count = int(
            (df["G3"] >= 10).sum()
        )

        fail_count = int(
            (df["G3"] < 10).sum()
        )

        pass_fail = {
            "Pass": pass_count,
            "Fail": fail_count
        }

        # =================================
        # ABSENCES ANALYSIS
        # =================================

        absence_analysis = (
            df.groupby("absences")["G3"]
            .mean()
            .round(2)
            .to_dict()
        )

        # =================================
        # CORRELATION WITH FINAL GRADE
        # =================================

        numeric_df = df.select_dtypes(
            include="number"
        )

        correlations = (
            numeric_df.corr()["G3"]
            .drop("G3")
            .dropna()
            .sort_values(
                ascending=False
            )
            .round(2)
            .to_dict()
        )

        # =================================
        # RENDER DATA ANALYSIS PAGE
        # =================================

        return render_template(
            "data_analysis.html",

            total_students=total_students,
            average_age=average_age,

            average_g1=average_g1,
            average_g2=average_g2,
            average_g3=average_g3,

            average_absences=average_absences,

            gender_counts=gender_counts,
            age_counts=age_counts,

            grade_progression=grade_progression,
            study_analysis=study_analysis,

            pass_fail=pass_fail,
            absence_analysis=absence_analysis,

            correlations=correlations
        )

    except Exception as e:

        app.logger.exception(
            "Data Analysis failed"
        )

        return f"Data Analysis Error: {str(e)}", 500


# =========================================
# MODEL PERFORMANCE COMPARISON
# =========================================

@app.route("/model-performance")
def model_performance():

    try:
        results_df = pd.read_csv(RESULTS_PATH)

        # Round numerical metrics
        results_df = results_df.round(3)

        # Pass / Fail results
        pass_results = results_df[
            results_df["Task"] == "Pass/Fail Prediction"
        ]

        # Grade prediction results
        grade_results = results_df[
            results_df["Task"] == "Grade Prediction"
        ]

        return render_template(
            "model_performance.html",

            results=results_df.to_dict(
                orient="records"
            ),

            pass_results=pass_results.to_dict(
                orient="records"
            ),

            grade_results=grade_results.to_dict(
                orient="records"
            )
        )

    except Exception as e:
        app.logger.exception(
            "Model performance page failed"
        )

        return f"Model Performance Error: {str(e)}", 500


# =========================================
# RUN APPLICATION
# =========================================

if __name__ == "__main__":

    app.run(debug=True)
