import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(
    page_title="Credit Card Fraud Detection",
    page_icon="💳",
    layout="wide"
)
model = joblib.load("Fraud_detection_model.pkl")

st.title("Credit Card Fraud Detection")
st.write("Enter the transaction details to check whether the transaction is is potentially fradulent.")

st.subheader("Transaction Details")

col1, col2 = st.columns(2)

with col1:
    time = st.number_input(
        "Transaction Time",
        min_value = 0.0,
        value = 0.0,
        step = 1.0

    )
with col2:
    amount = st.number_input(
        "Transaction Amount",
        min_value= 0.0,
        value= 0.0,
        step = 0.01
    )
st.subheader("Transaction Features")
st.caption("Enter the v1-v28 feature values used by the trained model.")
features = {}

cols = st.columns(4)

for i in range(1, 29):
    with cols[(i- 1) % 4 ]:
        features[f"V{i}"] = st.number_input(
            f"V{i}",
            value= 0.0,
            format ="%.6f"
        )

st.divider()

st.subheader("Fraud Detection")

if st.button("Analyze Transaction", use_container_width=True):

    input_data = {
        "Time": time
    }

    input_data.update(features)
    input_data["Amount"] = amount
    input_df = pd.DataFrame([input_data])

    input_df = input_df[
        [
            "Time",
            "V1","V2","V3","V4","V5","V6","V7",
            "V8","V9","V10","V11","V12","V13","V14",
            "V15","V16","V17","V18","V19","V20","V21",
            "V22","V23","V24","V25","V26","V27","V28",
            "Amount"
        ]
    ]

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0]

    if prediction ==1:
        st.error("🚨 Fradulent Transaction Detected")
    else:
        st.success("Legitimate Transaction")

    st.subheader("Prediction Probability")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Legitimate Transaction",f"{probability[0] * 100:.2f}%")
    with col2:
        st.metric(" Fraud Transaction", f"{probability[1] * 100:.2f}%")