import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load("knn_trend_model.pkl")

st.title("📈 Trading Trend Prediction using KNN")

st.write("Enter market indicators to predict trend")

# User Inputs
rsi = st.number_input("RSI Value", min_value=0.0)
ma = st.number_input("Moving Average", min_value=0.0)
volume = st.number_input("Volume", min_value=0)

# Predict button
if st.button("Predict Trend"):

    input_data = np.array([[rsi, ma, volume]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("📊 Market Trend: Uptrend")
    else:
        st.error("📉 Market Trend: Downtrend")