import pandas as pd
from pathlib import Path
from sklearn.ensemble import IsolationForest

# Project folder
ROOT = Path(__file__).resolve().parent

# Dataset path
DATA_FILE = ROOT / "data" / "energy_consumption.csv"

# Load dataset
df = pd.read_csv(DATA_FILE)

print("Energy Consumption Dataset")
print(df.head())

# Clean energy data
df["energy_kwh"] = pd.to_numeric(
    df["energy_kwh"], errors="coerce"
)

df = df.dropna(subset=["energy_kwh"]).copy()

# Check minimum records
if len(df) < 5:
    raise ValueError(
        "At least 5 valid records are required."
    )

# Machine Learning Model
model = IsolationForest(
    contamination="auto",
    random_state=42
)

# Train and predict
predictions = model.fit_predict(
    df[["energy_kwh"]]
)

# Convert predictions into labels
df["anomaly_status"] = [
    "Anomaly" if value == -1 else "Normal"
    for value in predictions
]

# Save results
OUTPUT_FILE = (
    ROOT / "data" / "anomaly_detection_results.csv"
)

df.to_csv(OUTPUT_FILE, index=False)

# Display results
print("\nMachine Learning Anomaly Detection Results")
print(df[["energy_kwh", "anomaly_status"]])

print("\nAnomaly Summary")
print(df["anomaly_status"].value_counts())

print("\nResults saved to:", OUTPUT_FILE)