import streamlit as st
import requests

st.title("📊 Customer Churn Predictor")

tenure = st.slider("Tenure (months)", 0, 72)
monthly = st.number_input("Monthly Charges", 0.0, 200.0)

contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
support = st.selectbox("Tech Support", ["Yes", "No"])

if st.button("Predict"):

    data = {
        "tenure": tenure,
        "MonthlyCharges": monthly,
        "Contract": contract,
        "InternetService": internet,
        "TechSupport": support
    }

    res = requests.post("http://127.0.0.1:8000/predict", json=data)
    result = res.json()

    prob = result["probability"]

    if result["churn"] == 1:
        st.error(f"⚠️ High Risk of Churn ({prob:.2f})")
    else:
        st.success(f"✅ Low Risk ({prob:.2f})")