# 🎓 Student Performance Prediction

A Machine Learning project that predicts a student's final academic grade using demographic, family, school, lifestyle, attendance, and previous academic performance data.

## 🌐 Live Demo

🚀 **Try the deployed application here:**

[Student Performance Prediction – Live Application](https://student-performance-prediction-9fhmxmdmcyhpht45fr4xvs.streamlit.app/)

## 📌 Project Overview

This project uses real-world student data to build a Machine Learning model capable of predicting a student's final grade (G3).

The project includes:

- Exploratory Data Analysis (EDA)
- Data preprocessing
- Categorical feature encoding
- Multiple Machine Learning models
- Model evaluation
- Cross-validation
- Model saving using Joblib
- An interactive Streamlit web application for predictions

## 📊 Dataset

The project uses the **UCI Student Performance Dataset**.

The dataset contains student information collected from two Portuguese secondary schools.

For this project, the Mathematics dataset (`student-mat.csv`) is used.

- **Records:** 395 students
- **Features:** 32 input features
- **Target:** G3 (Final Grade)
- **Grade Range:** 0–20

**Dataset Source:**

[UCI Machine Learning Repository](https://doi.org/10.24432/C5TG7T)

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

The project includes an interactive web application built using Streamlit.

Users can enter student information through the web interface and receive a predicted final academic grade.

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
└── .gitignore
```

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

## ▶️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/kadeejashiba231-lgtm/student-performance-prediction.git
```

### 2. Navigate to the project folder

```bash
cd student-performance-prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📈 Future Improvements

Possible improvements include:

- Adding more datasets
- Trying additional regression algorithms
- Hyperparameter tuning
- Feature importance visualization
- Prediction confidence/range
- Further improvements to the user interface

## 👩‍💻 Author

**Kadeeja Shiba**

Developed as a Machine Learning project demonstrating data analysis, model development, evaluation, and deployment using Streamlit.
