# 🎓 Student Performance Prediction System

An end-to-end Machine Learning project that predicts student academic performance using behavioral and academic data. This system helps identify at-risk students, improve outcomes, and enable data-driven decision-making in education.

---

## 🚀 Project Overview

This project builds a complete ML pipeline that:
- Processes student data
- Performs exploratory data analysis (EDA)
- Trains predictive models
- Evaluates performance
- Generates insights
- Provides a deployable structure

---

## 🎯 Problem Statement

Educational institutions often struggle to identify students who may underperform. This project aims to:

- Predict student performance (average score)
- Identify key factors affecting results
- Enable early intervention strategies
- Support personalized learning approaches

---

## 🧠 Key Features

- 📊 Data preprocessing & cleaning  
- 📈 Exploratory Data Analysis (EDA)  
- 🤖 Machine Learning model training  
- 📉 Model evaluation (RMSE, R² Score)  
- 🔮 Prediction system  
- 📊 Visualization & insights  
- 🧩 Modular and scalable architecture  

---

## 🗂️ Project Structure
Student-Performance-Prediction/
│
├── data/
│ ├── raw/
│ ├── processed/
│
├── notebooks/
│ ├── 01_eda.ipynb
│ ├── 02_model_training.ipynb
│
├── src/
│ ├── data_preprocessing.py
│ ├── feature_engineering.py
│ ├── train_model.py
│ ├── evaluate_model.py
│ ├── predict.py
│ ├── visualize.py
│
├── models/
│ └── model.pkl
│
├── outputs/
│ ├── plots/
│ └── reports/
│
├── images/
│ ├── correlation_heatmap.png
│ ├── test_prep_vs_score.png
│ └── ...
│
├── main.py
├── requirements.txt
└── README.md

---

## 📊 Dataset

- Source: [Kaggle - Students Performance Dataset](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)
- File used: `StudentsPerformance.csv`

### Features:
- Gender  
- Race/Ethnicity  
- Parental Level of Education  
- Lunch  
- Test Preparation Course  
- Math, Reading, Writing Scores  

### 🎯 Target:
- `average_score` (calculated)

---

## ⚙️ Tech Stack

- **Language:** Python 🐍  
- **Libraries:**  
  - pandas, numpy  
  - scikit-learn  
  - matplotlib, seaborn  
  - joblib  
- **Tools:** Jupyter Notebook, Git, GitHub  

---

## 🔄 Workflow
Raw Data → Preprocessing → EDA → Feature Engineering → Model Training → Evaluation → Prediction → Visualization

---

## 📈 Model Used

- Random Forest Regressor 🌳

### 📊 Evaluation Metrics:
- RMSE (Root Mean Squared Error)
- R² Score

---

## ▶️ How to Run

### 1. Clone the repository
git clone https://github.com/malavikap-596/Student-Performance-Prediction.git
cd Student-Performance-Prediction

### 2. Install dependencies
pip install -r requirements.txt

### 3. Run the pipeline
python main.py

---

## 📊 Outputs

- ✅ Cleaned dataset → `data/processed/`
- 📈 Plots → `outputs/plots/` & `images/`
- 📄 Metrics → `outputs/reports/`
- 🤖 Model → `models/model.pkl`

---

## 🔍 Key Insights

- Students completing test preparation perform better  
- Reading and writing scores are highly correlated  
- Parental education impacts performance  
- Performance distribution is approximately normal  

---

## 💡 Future Improvements

- Add classification (Pass/Fail, Risk Level)  
- Hyperparameter tuning  
- Model comparison (XGBoost, Gradient Boosting)  
- Streamlit dashboard for real-time predictions  
- Model explainability (SHAP)  

---

## 🎤 Interview Talking Points

- Built an end-to-end ML pipeline  
- Used feature engineering to improve predictions  
- Compared models and selected best-performing one  
- Structured project using modular architecture  
- Generated actionable insights from data  

---


## 👤 Author

MALAVIKA P
- GitHub: https://github.com/malavikap-596 
- LinkedIn: linkedin.com/in/malavika-p-5977b0316

---

⭐ If you found this project useful, give it a star!