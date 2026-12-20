
# Student Academic Performance Prediction and Analysis Using Machine Learning

## Project Overview

This project uses Machine Learning to predict students' academic performance based on demographic, social, and educational factors.

The system provides two prediction tasks:
- Pass/Fail Prediction
- Grade Category Prediction (A, B, C, D, F)

It also includes an interactive web application for student prediction, academic data visualization, and model performance comparison.

## Technologies Used

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML
- CSS
- JavaScript
- Chart.js

## Machine Learning Models

Three algorithms were evaluated:

1. Decision Tree
2. Random Forest
3. Logistic Regression

The best-performing model was selected separately for each prediction task.

## Main Features

- Student Academic Performance Prediction
- Pass/Fail Classification
- Grade Category Classification
- Academic Analytics Dashboard
- Model Performance Comparison
- Interactive Data Visualizations

## Dataset

Portuguese Secondary School Student Performance Dataset.

- Total Records: 395
- Total Features: 33
- Prediction Target: Final Grade (G3)

## Project Structure

- `app.py` - Flask application
- `data/` - Dataset
- `models/` - Trained Machine Learning models
- `config/` - Model input configurations
- `templates/` - HTML pages
- `static/` - CSS and JavaScript files

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser:

http://127.0.0.1:5000

## Project Purpose

This project demonstrates how Machine Learning can support student academic performance analysis and early identification of students who may be at risk of failing.
