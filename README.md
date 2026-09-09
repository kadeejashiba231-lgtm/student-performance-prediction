# 🎓 Student Performance Prediction

A machine learning project that predicts a student's final academic grade using demographic, family, school, lifestyle, attendance, and previous academic performance data.

## 📌 Project Overview

This project uses real-world student data to build a machine learning model capable of predicting a student's final grade (G3).

The project includes:

- Exploratory Data Analysis (EDA)
- Data preprocessing
- Categorical feature encoding
- Multiple machine learning models
- Model evaluation
- Cross-validation
- Model saving using Joblib
- A Streamlit web application for interactive predictions

## 📊 Dataset

The project uses the **UCI Student Performance Dataset**.

The dataset contains student information collected from two Portuguese secondary schools.

For this project, the Mathematics dataset (`student-mat.csv`) is used.

- **Records:** 395 students
- **Features:** 32 input features
- **Target:** G3 (final grade)
- **Grade range:** 0–20

Dataset source:

UCI Machine Learning Repository  
https://doi.org/10.24432/C5TG7T

## 🧠 Machine Learning Models

Three regression models were trained and evaluated:

1. Linear Regression
2. Random Forest Regressor
3. Gradient Boosting Regressor

### Model Performance

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | 1.647 | 2.378 | 0.724 |
| Random Forest | 1.186 | 2.002 | 0.804 |
| Gradient Boosting | 1.147 | 2.014 | 0.802 |

Random Forest was selected as the final model based on its cross-validation performance.

### Cross-Validation

Random Forest achieved an average 5-fold cross-validation R² score of approximately **0.902**.

## 🔍 Features Used

The model uses information such as:

- School and demographic information
- Family background
- Parent education and occupation
- Study time
- Previous failures
- School and family support
- Extra-curricular activities
- Internet access
- Lifestyle information
- Absences
- First period grade (G1)
- Second period grade (G2)

## 🌐 Streamlit Application

The project includes an interactive web application built with Streamlit.

Users can enter student information through the web interface and receive a predicted final grade.

The application also provides a simple performance category:

- 🌟 Excellent Performance
- 👍 Good Performance
- 📚 Average Performance
- ⚠️ Needs Improvement

## 📁 Project Structure

```text
student-performance-prediction/
│
├── data/
│   └── student-mat.csv
│
├── models/
│   └── student_performance_model.pkl
│
├── notebooks/
│   └── student_performance_analysis.ipynb
│
├── src/
│   └── predict.py
│
├── app.py
├── README.md
├── requirements.txt
└── venv/

⚙️ Technologies Used
-Python
-Pandas
-NumPy
-Matplotlib
-Seaborn
-Scikit-learn
-Joblib
-Streamlit
-Jupyter Notebook

▶️ How to Run
1. Clone the repository

  git clone YOUR_GITHUB_REPOSITORY_URL
  cd student-performance-prediction

2. Create and activate a virtual environment

  python -m venv venv

Windows:

venv\Scripts\activate

3. Install dependencies
  pip install -r requirements.txt

4. Run the Streamlit application

  python -m streamlit run app.py

The application will open in your browser.

📈 Future Improvements

Possible improvements include:

-Adding more datasets
-Trying additional regression algorithms
-Hyperparameter tuning
-Feature importance visualization
-Prediction confidence/range
-Improved user interface
-Deploying the application online

👩‍💻 Author
Kadeeja Shiba

Developed as a machine learning project demonstrating data analysis, model development, evaluation, and deployment using Streamlit.