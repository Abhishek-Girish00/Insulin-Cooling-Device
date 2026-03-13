import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
import time

# Page Configuration
st.set_page_config(page_title="Insulin Smart Cooler", layout="centered")
st.title("💉 AI-Enabled Insulin Cooling Monitor")
st.markdown("Real-time Peltier thermal monitoring and predictive safety alerting.")

# Load Data and Train Baseline Model (Phase 1)
@st.cache_resource
def load_model_and_data():
    # Load the synthetic MATLAB dataset
    try:
        data = pd.read_csv('../docs/insulin_data_fullrange.csv')
    except FileNotFoundError:
        st.error("Dataset not found. Please ensure 'insulin_data_fullrange.csv' is in the docs/ folder.")
        st.stop()
        
    # Train the Phase 1 Linear Regression Baseline
    X = data[['Time', 'AmbientTemp', 'Battery']]
    y = data['ChamberTemp']
    model = LinearRegression()
    model.fit(X, y)
    
    return model, data

model, data = load_model_and_data()

# Simulate Live Refresh (Grabbing the latest state)
# In a physical prototype, this would read from the ESP32 via MQTT
latest_data = data.iloc[-1]
current_time = latest_data['Time']
ambient_temp = latest_data['AmbientTemp']
battery = latest_data['Battery']
actual_chamber = latest_data['ChamberTemp']

# Make 1-step-ahead Prediction
X_latest = pd.DataFrame([[current_time, ambient_temp, battery]], columns=['Time', 'AmbientTemp', 'Battery'])
predicted_temp = model.predict(X_latest)[0]

# Dashboard Metrics Display
col1, col2, col3 = st.columns(3)
col1.metric("Ambient Temp", f"{ambient_temp:.1f} °C")
col2.metric("Chamber Temp", f"{actual_chamber:.1f} °C")
col3.metric("Battery Level", f"{battery:.1f} %")

st.divider()

# Three-Tier Safety Alerting Logic
st.subheader("AI Predictive Status")

if predicted_temp > 8.0:
    st.error(f"🚨 CRITICAL EXCURSION: Predicted temperature is {predicted_temp:.2f} °C. Immediate cooling action required!")
elif predicted_temp < 2.0:
    st.error(f"🚨 WARNING: Predicted temperature is {predicted_temp:.2f} °C. Freezing risk!")
elif predicted_temp > 7.0:
    st.warning(f"⚠️ AMBER ALERT: Predicted temperature is {predicted_temp:.2f} °C. Approaching upper safety boundary.")
else:
    st.success(f"✅ SAFE: Predicted temperature is {predicted_temp:.2f} °C. Operating within nominal 2–8 °C range.")

# Auto-refresh placeholder (simulating live IoT feed)
st.caption("Auto-refreshing IoT sensor feed (Simulated Phase 1 Environment)")
