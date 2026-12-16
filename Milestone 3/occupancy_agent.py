import pandas as pd

def run_occupancy_agent():

    # Load occupancy dataset
    df = pd.read_csv("data/occupancy_data.csv")

    # Calculate space utilization
    df["occupancy_percentage"] = (
        df["occupied_people"] / df["capacity"]
    ) * 100

    # Detect overcrowding
    df["status"] = df["occupancy_percentage"].apply(
        lambda x: "Overcrowded" if x > 100
        else "High Occupancy" if x >= 80
        else "Normal"
    )

    # Generate occupancy insights
    total_records = len(df)
    average_occupancy = df["occupancy_percentage"].mean()
    overcrowded_rooms = (df["status"] == "Overcrowded").sum()
    high_occupancy_rooms = (df["status"] == "High Occupancy").sum()

    print("===== OCCUPANCY AGENT REPORT =====")
    print("Total Records:", total_records)
    print("Average Occupancy:", round(average_occupancy, 2), "%")
    print("Overcrowded Records:", overcrowded_rooms)
    print("High Occupancy Records:", high_occupancy_rooms)

    print("\nOccupancy Details:")
    print(df)

    # Save results
    df.to_csv("data/occupancy_analysis_results.csv", index=False)

    print("\nOccupancy analysis completed successfully!")
    print("Results saved to data/occupancy_analysis_results.csv")


if __name__ == "__main__":
    run_occupancy_agent()