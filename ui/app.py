import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("models/fatigue_model.pkl")

st.set_page_config(page_title="Cognitive Fatigue Detection", layout="centered")

st.title("🧠 Cognitive Fatigue Detection System")
st.markdown("Predict mental fatigue based on behavioral patterns.")

# Inputs
typing_speed = st.slider("Typing Speed (chars/sec)", 1.0, 10.0, 5.0)
error_rate = st.slider("Error Rate", 0.0, 0.5, 0.1)
pause_frequency = st.slider("Pause Frequency", 0.0, 10.0, 3.0)
mouse_variance = st.slider("Mouse Variance", 0.0, 100.0, 50.0)
session_duration = st.slider("Session Duration (minutes)", 10.0, 180.0, 60.0)

if st.button("Predict"):
    features = np.array([[typing_speed, error_rate, pause_frequency, mouse_variance, session_duration]])
    prediction = model.predict(features)[0]

    labels = {0: "🟢 Focus", 1: "🟡 Normal", 2: "🔴 Fatigue"}

    st.success(f"Predicted State: {labels[prediction]}")