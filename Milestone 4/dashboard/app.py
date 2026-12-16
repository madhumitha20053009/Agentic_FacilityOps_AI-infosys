
import sys
from pathlib import Path

import streamlit as st
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agents.energy_agent import run_energy_agent
from database.db import save_energy_data

st.set_page_config(
    page_title="Agentic FacilityOps AI",
    layout="wide"
)

st.title("Agentic FacilityOps AI")
st.subheader("Smart Energy Monitoring and Anomaly Detection Dashboard")
st.divider()

# Run Energy Agent
result = run_energy_agent()
df = result["data"]

# Save data to SQLite
save_energy_data(df)

# Energy Overview
st.header("Energy Consumption Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Energy Usage", f"{df['energy_kwh'].sum():.2f} kWh")
col2.metric("Average Daily Usage", f"{result['average_usage']:.2f} kWh")
col3.metric("Detected Anomalies", len(result["anomalies"]))

st.divider()

# Daily Energy Chart
st.header("Daily Energy Consumption")

if not df.empty:
    st.line_chart(df.set_index("date")["energy_kwh"])
else:
    st.warning("No energy data available.")

st.divider()

# Energy Status Analysis
st.header("Energy Status Analysis")

anomaly_count = len(result["anomalies"])
normal_count = max(0, len(df) - anomaly_count)

status_count = pd.Series({
    "Normal": normal_count,
    "Anomaly": anomaly_count
})

st.bar_chart(status_count)

st.divider()

# Anomaly Alerts
st.header("Anomaly Detection Alerts")

if result["anomalies"]:
    st.error("High Energy Consumption Detected!")

    st.dataframe(result["anomalies"], use_container_width=True)
else:
    st.success("No abnormal energy consumption detected.")

st.divider()

# AI Recommendations
st.header("AI-Based Energy Saving Recommendations")

for recommendation in result["recommendations"]:
    st.write("- " + recommendation)

st.divider()

# Energy Records
st.header("Energy Consumption Records")
st.dataframe(df, use_container_width=True)

# Threshold
st.info(
    f"Anomaly Detection Threshold: {result['threshold']:.2f} kWh"
)
# Milestone 2 - Machine Learning Results

st.divider()
st.header("Milestone 2 - Machine Learning Analysis")

ml_file = ROOT / "data" / "anomaly_detection_results.csv"

if ml_file.exists():
    ml_df = pd.read_csv(ml_file)

    st.subheader("Machine Learning Anomaly Detection Results")
    st.dataframe(ml_df, use_container_width=True)

    if "anomaly_status" in ml_df.columns:
        anomaly_total = (
            ml_df["anomaly_status"] == "Anomaly"
        ).sum()

        st.metric("ML Detected Anomalies", int(anomaly_total))
else:
    st.warning("Machine Learning results file not found.")

# Smart Energy-Saving Recommendations

st.subheader("Smart Energy-Saving Recommendations")

recommendation_file = (
    ROOT / "data" / "smart_recommendations.txt"
)

if recommendation_file.exists():
    with open(recommendation_file, "r", encoding="utf-8") as file:
        recommendations = file.readlines()

    for recommendation in recommendations:
        st.write(recommendation.strip())
else:
    st.warning("Recommendations file not found.")
    # Milestone 2 - Energy Consumption Prediction

st.divider()
st.header("Energy Consumption Prediction")

prediction_file = ROOT / "data" / "energy_predictions.csv"

if prediction_file.exists():
    prediction_df = pd.read_csv(prediction_file)

    st.subheader("Next 7 Days Energy Forecast")

    st.dataframe(prediction_df, use_container_width=True)

    st.line_chart(
        prediction_df.set_index("Future Day")[
            "Predicted Energy (kWh)"
        ]
    )

    st.metric(
        "Day 1 Predicted Energy",
        f"{prediction_df['Predicted Energy (kWh)'].iloc[0]:.2f} kWh"
    )
else:
    st.warning("Energy prediction file not found.")
    # Milestone 2 - Downloadable Reports

st.divider()
st.header("Download Energy Reports")

# Download prediction report
prediction_file = ROOT / "data" / "energy_predictions.csv"

if prediction_file.exists():
    with open(prediction_file, "rb") as file:
        st.download_button(
            label="Download Energy Prediction Report",
            data=file,
            file_name="energy_predictions.csv",
            mime="text/csv"
        )

# Download anomaly detection report
anomaly_file = ROOT / "data" / "anomaly_detection_results.csv"

if anomaly_file.exists():
    with open(anomaly_file, "rb") as file:
        st.download_button(
            label="Download Anomaly Detection Report",
            data=file,
            file_name="anomaly_detection_results.csv",
            mime="text/csv"
        )

# Download recommendations
recommendation_file = ROOT / "data" / "smart_recommendations.txt"

if recommendation_file.exists():
    with open(recommendation_file, "rb") as file:
        st.download_button(
            label="Download Energy Recommendations",
            data=file,
            file_name="smart_recommendations.txt",
            mime="text/plain"
        )
        # =====================================
# MILESTONE 3 - OCCUPANCY & SECURITY
# =====================================

st.divider()
st.title("Milestone 3 - Occupancy & Security Intelligence")

# Occupancy Analysis
st.header("Occupancy Intelligence")

occupancy_file = ROOT / "data" / "occupancy_analysis_results.csv"

if occupancy_file.exists():
    occupancy_df = pd.read_csv(occupancy_file)

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Space Utilization",
        f"{occupancy_df['occupancy_percentage'].mean():.2f}%"
    )

    col2.metric(
        "High Occupancy Records",
        int((occupancy_df["status"] == "High Occupancy").sum())
    )

    st.subheader("Occupancy Analysis Results")
    st.dataframe(occupancy_df, use_container_width=True)

    st.bar_chart(
        occupancy_df.set_index("room")["occupancy_percentage"]
    )
else:
    st.warning("Occupancy analysis results not found.")
    st.subheader("Occupancy Heatmap")

    heatmap_data = occupancy_df.pivot_table(
        index="room",
        columns="timestamp",
        values="occupancy_percentage",
        aggfunc="mean"
    )

    st.dataframe(
        heatmap_data.style.background_gradient(cmap="YlOrRd").format("{:.1f}%"),
        use_container_width=True
    )

# Occupancy Prediction
st.header("Occupancy Forecasting")

occupancy_prediction_file = ROOT / "data" / "occupancy_predictions.csv"

if occupancy_prediction_file.exists():
    occupancy_prediction_df = pd.read_csv(occupancy_prediction_file)

    st.dataframe(occupancy_prediction_df, use_container_width=True)

    st.line_chart(
        occupancy_prediction_df.set_index("Future_Record")
    )
else:
    st.warning("Occupancy prediction results not found.")

# Security Intelligence
st.header("Security Monitoring & Alerts")

security_file = ROOT / "data" / "security_analysis_results.csv"

if security_file.exists():
    security_df = pd.read_csv(security_file)

    alert_count = (security_df["security_alert"] == "HIGH").sum()

    col1, col2 = st.columns(2)

    col1.metric("Total Access Records", len(security_df))
    col2.metric("Unauthorized Access Alerts", int(alert_count))

    st.subheader("Security Alert Details")

    alerts_df = security_df[
        security_df["security_alert"] == "HIGH"
    ]

    if not alerts_df.empty:
        st.error("Unauthorized Access Detected!")
        st.dataframe(alerts_df, use_container_width=True)
    else:
        st.success("No unauthorized access detected.")

    st.subheader("Complete Security Records")
    st.dataframe(security_df, use_container_width=True)

else:
    st.warning("Security analysis results not found.")

st.caption("Agentic FacilityOps AI - Milestone 3")
st.caption("Agentic FacilityOps AI - Milestone 1")
