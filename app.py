import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier

# Page Config
st.set_page_config(page_title="FraudGuard AI", page_icon="🛡️", layout="wide")

st.title("🛡️ FraudGuard: Financial Anomaly Detection")
st.markdown("Analyzing transaction patterns to prevent unauthorized credit card usage.")

# --- STEP 1: GENERATE SYNTHETIC DATA ---
@st.cache_data
def load_data():
    np.random.seed(42)
    n_rows = 2000
    data = pd.DataFrame({
        'Transaction_Amount': np.random.exponential(scale=100, size=n_rows),
        'Distance_from_Home': np.random.normal(loc=10, scale=30, size=n_rows).clip(0),
        'Hour_of_Day': np.random.randint(0, 24, size=n_rows),
        'Is_International': np.random.choice([0, 1], size=n_rows, p=[0.9, 0.1]),
        'Is_Fraud': np.random.choice([0, 1], size=n_rows, p=[0.96, 0.04])
    })
    # Make fraud transactions look "suspicious"
    data.loc[data['Is_Fraud'] == 1, 'Transaction_Amount'] *= 5
    data.loc[data['Is_Fraud'] == 1, 'Distance_from_Home'] *= 10
    return data

df = load_data()

# --- STEP 2: TRAIN A SIMPLE MODEL ---
X = df.drop('Is_Fraud', axis=1)
y = df['Is_Fraud']
model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

# --- SIDEBAR NAVIGATION ---
st.sidebar.header("Navigation")
page = st.sidebar.radio("Go to", ["Live Risk Scanner", "Fraud Analytics Hub"])

# --- PAGE 1: LIVE SCANNER ---
if page == "Live Risk Scanner":
    st.subheader("🔍 Transaction Risk Assessment")
    st.write("Enter transaction details to check for fraud probability.")
    
    col1, col2 = st.columns(2)
    with col1:
        amt = st.number_input("Amount ($)", 0.0, 10000.0, 50.0)
        dist = st.number_input("Distance from Home (km)", 0.0, 5000.0, 5.0)
    with col2:
        hour = st.slider("Hour of Day", 0, 23, 12)
        intl = st.selectbox("International?", ["No", "Yes"])
        intl_val = 1 if intl == "Yes" else 0

    if st.button("Run Security Check"):
        input_data = [[amt, dist, hour, intl_val]]
        prediction = model.predict(input_data)[0]
        prob = model.predict_proba(input_data)[0][1]
        
        st.write("---")
        if prediction == 1 or prob > 0.5:
            st.error(f"🚨 CRITICAL ALERT: Fraudulent Pattern Detected! (Risk: {prob*100:.1f}%)")
        else:
            st.success(f"✅ Transaction Verified (Risk: {prob*100:.1f}%)")

# --- PAGE 2: ANALYTICS HUB ---
else:
    st.subheader("📊 Fraud Patterns & Correlation")
    
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Amount vs. Fraud Status**")
        fig, ax = plt.subplots()
        sns.boxplot(x='Is_Fraud', y='Transaction_Amount', data=df, ax=ax, palette="Reds")
        st.pyplot(fig)
        
    with col2:
        st.write("**Feature Importance**")
        # Visualizing what the AI looks for
        feat_importances = pd.Series(model.feature_importances_, index=X.columns)
        fig, ax = plt.subplots()
        feat_importances.nlargest(4).plot(kind='barh', color='skyblue')
        st.pyplot(fig)