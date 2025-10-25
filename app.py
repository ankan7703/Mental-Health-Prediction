import streamlit as st
import pandas as pd
import joblib
import numpy as np
from sklearn.preprocessing import StandardScaler


model = joblib.load("RandomForest.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")

st.set_page_config(page_title="Mental Health Prediction", layout="wide")
st.title("Mental Health Status Prediction App By Ankan Paul")
st.markdown("### Enter your details below to predict your Mental Health Status")


col1, col2 = st.columns(2)

with col1:
    Age = st.slider("Age", 10, 100, 25)
    Gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    Work_Pressure = st.slider("Work Pressure (1-10)", 1, 10, 5)
    Sleep_Hours = st.slider("Sleep Hours per Day", 0, 12, 7)

with col2:
    Study_Hours = st.slider("Study Hours per Day", 0, 12, 4)
    Financial_Stress = st.slider("Financial Stress (1-10)", 1, 10, 5)
    Family_History = st.selectbox("Any Family History of Mental Illness?", ["Yes", "No"])
    Happiness_Level = st.slider("Happiness Level (1-10)", 1, 10, 6)


input_data = pd.DataFrame({
    "Age": [Age],
    "Gender": [Gender],
    "Work_Pressure": [Work_Pressure],
    "Sleep_Hours": [Sleep_Hours],
    "Study_Hours": [Study_Hours],
    "Financial_Stress": [Financial_Stress],
    "Family_History": [Family_History],
    "Happiness_Level": [Happiness_Level]
})

input_encoded = pd.get_dummies(input_data)
input_encoded = input_encoded.reindex(columns=columns, fill_value=0)

input_scaled = scaler.transform(input_encoded)


if st.button("🔮 Predict Mental Health Status"):
    prediction = model.predict(input_scaled)[0]
    st.success(f"🧩 Predicted Mental Health Score: **{prediction:.2f}**")

    if prediction < 3:
        st.error("⚠️ Poor Mental Health Condition")
    elif prediction < 6:
        st.warning("🙂 Moderate Mental Health Condition")
    else:
        st.success("🌈 Good Mental Health Condition")


st.markdown("---")
st.markdown("Developed by **Ankan Paul** | Data Science Enthusiast 💡")
