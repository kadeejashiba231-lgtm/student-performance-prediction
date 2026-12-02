import streamlit as st
import pandas as pd
import joblib

# Page settings
st.set_page_config(
    page_title="Smart Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

# Load trained model
model = joblib.load("models/student_performance_model (2).pkl")
# Title
st.title("🎓 Smart Student Performance Predictor")
st.write("Predict student performance and receive personalised academic suggestions.")

st.info(
    "Enter the student's academic details to estimate their final grade out of 20."
)

# Input fields
st.subheader("Student Academic Details")

g1 = st.slider("First Period Grade (G1)", 0, 20, 10)
g2 = st.slider("Second Period Grade (G2)", 0, 20, 10)

studytime = st.selectbox(
    "Weekly Study Time",
    [1, 2, 3, 4],
    format_func=lambda x: {
        1: "Less than 2 hours",
        2: "2 to 5 hours",
        3: "5 to 10 hours",
        4: "More than 10 hours"
    }[x]
)

failures = st.number_input(
    "Number of Past Class Failures",
    min_value=0,
    max_value=4,
    value=0
)

absences = st.number_input(
    "Number of School Absences",
    min_value=0,
    max_value=100,
    value=0
)

schoolsup = st.selectbox(
    "Extra School Support",
    ["yes", "no"]
)

famsup = st.selectbox(
    "Family Educational Support",
    ["yes", "no"]
)

# Prediction
if st.button("Predict Student Performance"):

    student_data = pd.DataFrame([{
        "G1": g1,
        "G2": g2,
        "studytime": studytime,
        "failures": failures,
        "absences": absences,
        "schoolsup": schoolsup,
        "famsup": famsup
    }])

    prediction = model.predict(student_data)[0]

    # Keep predicted grade within 0–20
    prediction = max(0, min(20, prediction))
    prediction = round(prediction, 2)

    st.subheader("Prediction Result")

    st.metric("Predicted Final Grade", f"{prediction}/20")

    # Performance category
    if prediction < 10:
        category = "At Risk"
        st.error("Performance Category: At Risk")
    elif prediction < 15:
        category = "Needs Improvement"
        st.warning("Performance Category: Needs Improvement")
    elif prediction < 18:
        category = "Good"
        st.success("Performance Category: Good")
    else:
        category = "Excellent"
        st.success("Performance Category: Excellent")

    # Personalised recommendations
    st.subheader("Personalised Academic Suggestions")

    suggestions = []

    if g1 < 10 or g2 < 10:
        suggestions.append(
            "Focus on improving subject understanding and revising previous lessons."
        )

    if studytime <= 2:
        suggestions.append(
            "Try following a regular study schedule and gradually increase study time."
        )

    if failures > 0:
        suggestions.append(
            "Give extra attention to subjects where you have faced difficulties."
        )

    if absences > 10:
        suggestions.append(
            "Improve class attendance to avoid missing important lessons."
        )

    if schoolsup == "no":
        suggestions.append(
            "Consider asking teachers for additional academic support."
        )

    if famsup == "no":
        suggestions.append(
            "Try discussing your learning goals with family members or a mentor."
        )

    if not suggestions:
        suggestions.append(
            "Continue your current study habits and maintain consistent performance."
        )

    for suggestion in suggestions:
        st.write("•", suggestion)

    st.caption(
        "Note: This prediction is an estimate based on historical student data. "
        "Actual results may vary."
    )
