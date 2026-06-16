import streamlit as st
import joblib

st.title("Salary Predictor")

experience = st.number_input("Enter years of experience")

st.write(experience)

model = joblib.load("salary_prediction.pkl")

if st.button("Predict"):
    prediction = model.predict([[experience]])

    st.success(f"Predicted Salary: {prediction[0]:,.2f}")