FraudGuard AI: Financial Anomaly Detection
[Live Demo Link (https://aditya7535-fraud-guard-ai-app-0gy4je.streamlit.app/)]
📖 Project Overview
FraudGuard AI is a real-time transaction monitoring dashboard designed to detect fraudulent credit card activity. Using Machine Learning (Random Forest), the system analyzes behavioral patterns such as transaction timing, geographical anomalies, and spending habits to assign a risk score to every transaction.

🚀 Key Features
Real-Time Risk Engine: Input transaction details to receive an instant risk probability score.

Security Alerts: Visual indicators (Success/Warning/Critical) based on AI-driven confidence intervals.

Behavioral Analytics: Visualizes the relationship between transaction amounts and fraud status using Seaborn distributions.

Feature Importance Mapping: Transparent AI that shows which factors (e.g., Distance, Amount) contributed most to a high-risk flag.

🛠️ Tech Stack
Language: Python 3.13

Machine Learning: Scikit-Learn (Random Forest Classifier)

Web Framework: Streamlit

Data Science: Pandas, NumPy

Visualization: Matplotlib, Seaborn

🧠 The AI Approach: Anomaly Detection
In financial data, fraud is a "needle in a haystack" (rare event). This project demonstrates:

Spatio-Temporal Analysis: Identifying high-risk transactions occurring at unusual hours or extreme distances from a user's home.

Pattern Recognition: Training a classifier to recognize the "signature" of a stolen card (e.g., high international spending combined with unusual amounts).
