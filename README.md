# Machine Failure Prediction using Machine Learning

## Project Overview

Machine Failure Prediction is a Machine Learning project developed to identify potential industrial machine failures using machine operational data.

The project applies data analysis, preprocessing, classification algorithms, and Random Forest optimization to predict machine failure.

A Streamlit web application is also developed to provide an interactive interface for machine failure prediction.

## Objectives

- Analyze industrial machine operational data.
- Perform Exploratory Data Analysis (EDA).
- Handle missing values.
- Apply data preprocessing techniques.
- Train and compare classification algorithms.
- Handle class imbalance using SMOTE.
- Optimize Random Forest using GridSearchCV.
- Develop an interactive Streamlit application.

## Dataset Information

- Dataset: AI4I 2020 Predictive Maintenance Dataset with Missing Values
- Records: 10,000
- Problem Type: Binary Classification
- Target Variable: Machine Failure

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Imbalanced-learn
- Streamlit
- Pickle

## Machine Learning Algorithms

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. K-Nearest Neighbors (KNN)

## Project Workflow

1. Data Loading
2. Data Understanding
3. Missing Value Handling
4. Exploratory Data Analysis
5. Data Preprocessing
6. Encoding
7. Train-Test Split
8. Feature Scaling
9. SMOTE for Imbalanced Data
10. Model Training
11. Model Comparison
12. Hyperparameter Tuning using GridSearchCV
13. Model Evaluation
14. Feature Importance Analysis
15. Model Saving

## Streamlit Web Application

An interactive web application developed using Streamlit.

### Features

- Input machine operational parameters.
- Predict machine failure using the trained model.
- Display prediction results.
- Simple and interactive user interface.

### Run the Application

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure

```text
Machine-Failure-Prediction-ML/
│
├── ai4i2020_missing.csv
├── ML_Project.ipynb
├── app.py
├── factory_bg.jpg
├── random_forest_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/mahroofa-m/Machine-Failure-Prediction-ML.git
```

### 2. Open project folder

```bash
cd Machine-Failure-Prediction-ML
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Jupyter Notebook

```bash
jupyter notebook ML_Project.ipynb
```

### 5. Run Streamlit Application

```bash
streamlit run app.py
```

## Future Improvements

- Real-time machine monitoring.
- Automated failure alerts.
- Model performance monitoring.
- Industrial IoT integration.

## Author

**Mahroofa M**

BSc Mathematics Graduate | Data Science Intern

Skills: Python | SQL | Data Analytics | Machine Learning

---

Developed as part of my Data Science and Machine Learning learning journey.
