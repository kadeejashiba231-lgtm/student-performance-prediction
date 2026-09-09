import os
import joblib
import pandas as pd
import streamlit as st

# Find the project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Find the saved model
model_path = os.path.join(
    BASE_DIR,
    "models",
    "student_performance_model.pkl"
)

# Load the trained model
model = joblib.load(model_path)

# Page settings
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓"
)

# Title
st.title("🎓 Student Performance Prediction")

st.write(
    "Enter student information to predict the final grade."
)


# Student Information
st.header("👤 Student Information")

col1, col2, col3 = st.columns(3)

with col1:
    school = st.selectbox("School", ["GP", "MS"])
    sex = st.selectbox("Sex", ["F", "M"])
    age = st.slider("Age", 15, 22, 17)

with col2:
    address = st.selectbox("Address", ["U", "R"])
    famsize = st.selectbox("Family Size", ["GT3", "LE3"])
    pstatus = st.selectbox(
        "Parent Cohabitation Status",
        ["A", "T"]
    )

with col3:
    medu = st.slider("Mother's Education", 0, 4, 2)
    fedu = st.slider("Father's Education", 0, 4, 2)


# Family and Education
st.header("🏠 Family & Education")

col1, col2, col3 = st.columns(3)

with col1:
    mjob = st.selectbox(
        "Mother's Job",
        ["teacher", "health", "services", "at_home", "other"]
    )

    fjob = st.selectbox(
        "Father's Job",
        ["teacher", "health", "services", "at_home", "other"]
    )

with col2:
    reason = st.selectbox(
        "Reason for Choosing School",
        ["home", "reputation", "course", "other"]
    )

    guardian = st.selectbox(
        "Guardian",
        ["mother", "father", "other"]
    )

with col3:
    traveltime = st.slider(
        "Travel Time",
        1, 4, 2
    )

    studytime = st.slider(
        "Weekly Study Time",
        1, 4, 2
    )

# School Support and Activities
st.header("📚 School Support & Activities")

col1, col2, col3 = st.columns(3)

with col1:
    schoolsup = st.selectbox(
        "Extra Educational Support",
        ["yes", "no"]
    )

    famsup = st.selectbox(
        "Family Educational Support",
        ["yes", "no"]
    )

with col2:
    paid = st.selectbox(
        "Extra Paid Classes",
        ["yes", "no"]
    )

    activities = st.selectbox(
        "Extra-Curricular Activities",
        ["yes", "no"]
    )

with col3:
    nursery = st.selectbox(
        "Attended Nursery School",
        ["yes", "no"]
    )

    higher = st.selectbox(
        "Wants Higher Education",
        ["yes", "no"]
    )


# Lifestyle and Personal Information
st.header("🌐 Lifestyle & Personal Information")

col1, col2, col3 = st.columns(3)

with col1:
    internet = st.selectbox(
        "Internet Access at Home",
        ["yes", "no"]
    )

    romantic = st.selectbox(
        "In a Romantic Relationship",
        ["yes", "no"]
    )

with col2:
    famrel = st.slider(
        "Family Relationship Quality",
        1, 5, 4
    )

    freetime = st.slider(
        "Free Time After School",
        1, 5, 3
    )

with col3:
    goout = st.slider(
        "Going Out With Friends",
        1, 5, 3
    )

    health = st.slider(
        "Current Health",
        1, 5, 3
    )

# Academic and Attendance Information
st.header("🎯 Academic & Attendance")

col1, col2, col3 = st.columns(3)

with col1:
    dalc = st.slider(
        "Workday Alcohol Consumption",
        1, 5, 1
    )

    walc = st.slider(
        "Weekend Alcohol Consumption",
        1, 5, 1
    )

with col2:
    absences = st.number_input(
        "Number of Absences",
        min_value=0,
        max_value=93,
        value=6,
        step=1
    )

    failures = st.slider(
        "Number of Past Class Failures",
        0, 3, 0
    )

with col3:
    G1 = st.slider(
        "First Period Grade (G1)",
        0, 20, 10
    )

    G2 = st.slider(
        "Second Period Grade (G2)",
        0, 20, 10
    )

# Prediction Button
st.divider()

if st.button("🎯 Predict Final Grade", type="primary"):

    student = pd.DataFrame([{
        "school": school,
        "sex": sex,
        "age": age,
        "address": address,
        "famsize": famsize,
        "Pstatus": pstatus,
        "Medu": medu,
        "Fedu": fedu,
        "Mjob": mjob,
        "Fjob": fjob,
        "reason": reason,
        "guardian": guardian,
        "traveltime": traveltime,
        "studytime": studytime,
        "failures": failures,
        "schoolsup": schoolsup,
        "famsup": famsup,
        "paid": paid,
        "activities": activities,
        "nursery": nursery,
        "higher": higher,
        "internet": internet,
        "romantic": romantic,
        "famrel": famrel,
        "freetime": freetime,
        "goout": goout,
        "Dalc": dalc,
        "Walc": walc,
        "health": health,
        "absences": absences,
        "G1": G1,
        "G2": G2
    }])

    prediction = model.predict(student)[0]

    st.subheader("🎓 Prediction Result")

    st.metric(
        label="Predicted Final Grade",
        value=f"{prediction:.2f} / 20"
    )

    if prediction >= 16:
        st.success("🌟 Excellent Performance")
        st.write("The student is predicted to have a strong academic performance.")

    elif prediction >= 12:
        st.info("👍 Good Performance")
        st.write("The student is predicted to have a good academic performance.")

    elif prediction >= 10:
        st.warning("📚 Average Performance")
        st.write("The student may benefit from additional study and academic support.")

    else:
        st.error("⚠️ Needs Improvement")
        st.write("The student may benefit from improving study habits, attendance, and academic performance.")

    