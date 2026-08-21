# 💳 Credit Card Fraud Detection

A machine learning application that detects potentially fraudulent credit card transactions using **Logistic Regression** and provides an interactive prediction interface built with **Streamlit**.

## 🚀 Overview

This project uses transaction data containing `Time`, `V1`–`V28`, and `Amount` features to classify transactions as either:

- ✅ Legitimate Transaction
- 🚨 Fraudulent Transaction

The trained machine learning model is integrated into a Streamlit web application where users can enter transaction feature values and receive an instant prediction along with the probability of fraud.

## 🧠 Machine Learning Model

The project uses:

- **Algorithm:** Logistic Regression
- **Task:** Binary Classification
- **Target:** `Class`
  - `0` → Legitimate
  - `1` → Fraudulent
- **Input Features:** `Time`, `V1`–`V28`, `Amount`

The dataset contains highly imbalanced fraud data. For model training, an equal number of legitimate and fraudulent transactions were selected to create a balanced training dataset.

## 🖥️ Streamlit Application

The application allows users to:

- Enter transaction time
- Enter transaction amount
- Enter V1–V28 transaction features
- Analyze the transaction
- View the predicted class
- View legitimate transaction probability
- View fraud probability

### Prediction Example

```text
Prediction: Legitimate Transaction

Legitimate Probability: 61.21%
Fraud Probability:      38.79%