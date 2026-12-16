import pandas as pd
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "energy_consumption.csv"
REPORT_FILE = BASE_DIR / "reports" / "facility_intelligence_report.txt"

ELECTRICITY_RATE = 8.0

def generate_report():
    df = pd.read_csv(DATA_FILE)

    total_energy = df["energy_kwh"].sum()
    average_energy = df["energy_kwh"].mean()
    max_energy = df["energy_kwh"].max()
    min_energy = df["energy_kwh"].min()

    estimated_cost = total_energy * ELECTRICITY_RATE
    potential_saving = estimated_cost * 0.10

    report = f"""
FACILITY INTELLIGENCE REPORT
Generated On: {datetime.now()}

Total Energy: {total_energy:.2f} kWh
Average Energy: {average_energy:.2f} kWh
Maximum Energy: {max_energy:.2f} kWh
Minimum Energy: {min_energy:.2f} kWh

Estimated Cost: Rs. {estimated_cost:.2f}
Potential 10% Savings: Rs. {potential_saving:.2f}

RECOMMENDATIONS
1. Switch off unused equipment.
2. Monitor high-energy equipment.
3. Schedule equipment usage efficiently.
4. Use energy-efficient lighting.
"""
    REPORT_FILE.write_text(report, encoding="utf-8")
    print("Facility Intelligence Report Generated!")
    print(f"Report saved at: {REPORT_FILE}")

if __name__ == "__main__":
    generate_report()
