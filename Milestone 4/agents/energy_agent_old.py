
from agents.energy_agent import run_energy_agent

# Run Energy Agent
result = run_energy_agent()

print("\n===== ENERGY AGENT REPORT =====")

print("\nAverage Energy Consumption:")
print(round(result["average_usage"], 2), "kWh")

print("\nAbnormal Energy Usage:")
for item in result["anomalies"]:
    print(item)

print("\nEnergy Saving Recommendations:")
for recommendation in result["recommendations"]:
    print("-", recommendation)

print("\n===== ANALYSIS COMPLETED =====")
