# Student Academic Performance Prediction and Analysis Using Machine Learning

## 📌 Project Overview

This project develops a Machine Learning-based system to predict and analyze students' academic performance using demographic, social, and educational factors.

The system focuses on two prediction tasks:

- **Pass/Fail Prediction:** Predicts whether a student is likely to pass or fail.
- **Grade Category Prediction:** Classifies students into five grade categories (A, B, C, D, F).

An interactive web application built with Flask allows users to enter student information, receive predictions, explore academic data, and compare Machine Learning model performance.

## 🎯 Project Objectives

- Analyze factors associated with students' academic performance.
- Develop Machine Learning models for academic performance prediction.
- Compare different classification algorithms.
- Identify students who may be at risk of failing.
- Present prediction results and analytical insights through an interactive dashboard.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Web Framework | Flask |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Frontend | HTML, CSS, JavaScript |
| Data Visualization | Chart.js |
| Development Environment | VS Code, Jupyter Notebook / Google Colab |

## 🤖 Machine Learning Models

Three Machine Learning algorithms were evaluated:

1. Decision Tree
2. Random Forest
3. Logistic Regression

The models were evaluated separately for both prediction tasks using a 5-fold Stratified Cross-Validation approach and test-set evaluation.

### Model Performance

**Pass/Fail Prediction**

- Best Model: Random Forest
- Test Accuracy: Approximately 87%
- Macro F1-score: Approximately 0.86

**Grade Category Prediction**

- Best Model: Logistic Regression
- Test Accuracy: Approximately 62%
- Macro F1-score: Approximately 0.61

Different algorithms performed best for the two prediction tasks.

## ✨ Main Features

### 1. Student Prediction
- Interactive student information form.
- Predicts Pass or Fail.
- Predicts Grade Category (A, B, C, D, F).
- Displays prediction results.

### 2. Academic Analytics Dashboard
- Total student statistics.
- Pass and Fail distribution.
- Grade category distribution.
- Academic performance insights.
- Study time and gender analysis.

### 3. Model Performance Comparison
- Compares Decision Tree, Random Forest, and Logistic Regression.
- Displays model evaluation results.
- Shows performance comparisons for both prediction tasks.

### 4. Data Analysis
- Student demographic analysis.
- Grade progression analysis (G1, G2, G3).
- Study time analysis.
- Absences and academic performance analysis.
- Correlation analysis.

## 📊 Dataset Description

**Dataset:** Portuguese Secondary School Student Performance Dataset.

| Description | Value |
|---|---:|
| Total Records | 395 |
| Total Columns | 33 |
| Input Features | 32 |
| Prediction Target | G3 (Final Grade) |
| Missing Values | 0 |

The dataset contains demographic, family, social, and educational information about secondary school students.

The G3 column represents the final student grade.

**Pass/Fail Classification:**
- Pass: G3 ≥ 10
- Fail: G3 < 10

**Grade Category Classification:**
- A: G3 ≥ 16
- B: G3 ≥ 14
- C: G3 ≥ 12
- D: G3 ≥ 10
- F: G3 < 10

*Note: The grade category thresholds are defined for this project.*

## 📁 Project Structure

```text
Student_Performance_Prediction/
│
├── app.py
├── requirements.txt
├── README.md
├── model_comparison_results.csv
│
├── data/
│   └── student-mat.csv
│
├── models/
│   ├── pass_fail_model.pkl
│   └── grade_model.pkl
│
├── config/
│   ├── feature_columns.json
│   └── input_config.json
│
├── templates/
│   ├── navbar.html
│   ├── index.html
│   ├── result.html
│   ├── dashboard.html
│   ├── model_performance.html
│   └── data_analysis.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        ├── dashboard.js
        ├── model_performance.js
        └── data_analysis.js
```

## 📓 Model Training Notebook

The complete Machine Learning development process is available in the Google Colab notebook.

[View Student Performance Model Training Notebook](notebooks/01_Student_Data_Preparation.ipynb)

The notebook includes:
- Data preprocessing and exploration
- Exploratory Data Analysis (EDA)
- Model training and comparison
- 5-Fold Stratified Cross-Validation
- Model evaluation
- Exporting trained models using Joblib

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Oaksoe25/student-performance-prediction
cd Student_Performance_Prediction
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Flask Application

```bash
python app.py
```

### 6. Open the Application

Visit the following URL in your browser:

```text
http://127.0.0.1:5000
```


## 📸 Application Screenshots

### Home / Student Prediction
![Home Page](screenshots/home.png)

### Prediction Result
![Prediction Result](screenshots/prediction.png)

### Academic Analytics Dashboard
![Dashboard](screenshots/dashboard.png)

### Model Performance Comparison
![Model Performance](screenshots/model-performance.png)

### Data Analysis
![Data Analysis](screenshots/data-analysis.png)


## ⚠️ Limitations

- Predictions are estimates based on the patterns learned from the dataset.
- The dataset represents Portuguese secondary school students, so results may not generalize to other education systems.
- Grade predictions are not guaranteed to match actual final grades.
- The system is intended as an academic demonstration and decision-support tool, not as a replacement for teachers' professional judgment.

## 🔮 Future Improvements

- Use larger and more diverse student datasets.
- Explore additional Machine Learning algorithms.
- Improve prediction performance, especially for grade categories.
- Add explainable AI techniques to understand prediction factors.
- Deploy the application online.
- Improve the system with more student progress tracking features.

## 🎓 Project Purpose

This project demonstrates the practical application of Data Science and Machine Learning in educational analytics.

It aims to show how student data can be analyzed to identify academic patterns, predict potential outcomes, and support early identification of students who may need additional academic assistance.

---

**Developed as an academic Machine Learning project.**