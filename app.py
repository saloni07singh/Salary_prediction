import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("salary_prediction_model.pkl")

st.title("Salary Prediction App")
st.write("Fill in the details below")

# Inputs
age = st.number_input("Age", min_value=18, max_value=65, value=30)
gender = st.selectbox("Gender", ["Male", "Female"])
education = st.selectbox("Education Level", ["High School", "Bachelor's", "Master's", "PhD"])
job_title = st.text_input("Job Title")
experience = st.number_input("Years of Experience", min_value=0, max_value=40, value=5)
country = st.text_input("Country")
race = st.text_input("Race")

# Simple encoding (must match training logic)
gender_map = {"Male": 1, "Female": 0}
education_map = {"High School": 0, "Bachelor's": 1, "Master's": 2, "PhD": 3}

gender = gender_map.get(gender, 0)
education = education_map.get(education, 0)

# Placeholder encoding for text features
job_title = 0
country = 0
race = 0

# Create input dataframe (ORDER MUST MATCH TRAINING)
input_data = pd.DataFrame([[
    age,
    gender,
    education,
    job_title,
    experience,
    country,
    race
]])

if st.button("Predict Salary"):
    prediction = model.predict(input_data)

    st.success(f"Predicted Salary: ${prediction[0]:,.2f}")
