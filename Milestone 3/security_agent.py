import pandas as pd

def run_security_agent():

    # Load security dataset
    df = pd.read_csv("data/security_data.csv")

    # Detect unauthorized access
    df["security_alert"] = df["access_status"].apply(
        lambda x: "HIGH" if str(x).strip().lower() == "unauthorized"
        else "Safe"
    )

    # Calculate security insights
    total_records = len(df)
    unauthorized_count = (df["security_alert"] == "HIGH").sum()

    print("===== SECURITY AGENT REPORT =====")
    print("Total Access Records:", total_records)
    print("High Severity Security Alerts:", unauthorized_count)

    print("\nSecurity Alerts:")

    alerts = df[df["security_alert"] == "HIGH"]

    if alerts.empty:
        print("No unauthorized access detected.")
    else:
        print(alerts[[
            "timestamp",
            "person_id",
            "access_location",
            "visitor_type"
        ]])

    # Save security analysis
    df.to_csv("data/security_analysis_results.csv", index=False)

    print("\nSecurity analysis completed successfully!")
    print("Results saved to data/security_analysis_results.csv")


if __name__ == "__main__":
    run_security_agent()