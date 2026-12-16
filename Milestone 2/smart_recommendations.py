import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent

DATA_FILE = ROOT / "data" / "anomaly_detection_results.csv"

df = pd.read_csv(DATA_FILE)

print("\nSMART ENERGY-SAVING RECOMMENDATIONS")

average_energy = df["energy_kwh"].mean()
max_energy = df["energy_kwh"].max()

anomaly_count = (df["anomaly_status"] == "Anomaly").sum()

print("\nAverage Energy Consumption:", round(average_energy, 2), "kWh")
print("Maximum Energy Consumption:", max_energy, "kWh")
print("Detected Anomalies:", anomaly_count)

recommendations = []

if anomaly_count > 0:
    recommendations.append(
        "Check equipment responsible for unusually high energy usage."
    )

if max_energy > average_energy:
    recommendations.append(
        "Monitor high-consumption periods to reduce energy wastage."
    )

recommendations.append(
    "Switch off electrical equipment when it is not in use."
)

recommendations.append(
    "Use energy-efficient lighting and equipment."
)

recommendations.append(
    "Monitor energy consumption regularly."
)

print("\nRecommended Actions:")

for number, recommendation in enumerate(recommendations, 1):
    print(f"{number}. {recommendation}")

output_file = ROOT / "data" / "smart_recommendations.txt"

with open(output_file, "w", encoding="utf-8") as file:
    for number, recommendation in enumerate(recommendations, 1):
        file.write(f"{number}. {recommendation}\n")

print("\nRecommendations saved to:", output_file)