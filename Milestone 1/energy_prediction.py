import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression

# Project folder
ROOT = Path(__file__).resolve().parent

# Load energy dataset
DATA_FILE = ROOT / "data" / "energy_consumption.csv"
df = pd.read_csv(DATA_FILE)

# Clean data
df["energy_kwh"] = pd.to_numeric(
    df["energy_kwh"], errors="coerce"
)
df = df.dropna(subset=["energy_kwh"]).copy()

# Create time index
df["day_number"] = range(len(df))

# Prepare model
X = df[["day_number"]]
y = df["energy_kwh"]

model = LinearRegression()
model.fit(X, y)

# Predict next 7 records
future_days = pd.DataFrame({
    "day_number": range(len(df), len(df) + 7)
})

predictions = model.predict(future_days)

# Display predictions
results = pd.DataFrame({
    "Future Day": range(1, 8),
    "Predicted Energy (kWh)": predictions
})

print("\nEnergy Consumption Prediction")
print(results.round(2))

# Save predictions
OUTPUT_FILE = ROOT / "data" / "energy_predictions.csv"
results.to_csv(OUTPUT_FILE, index=False)

print("\nPrediction saved to:", OUTPUT_FILE)