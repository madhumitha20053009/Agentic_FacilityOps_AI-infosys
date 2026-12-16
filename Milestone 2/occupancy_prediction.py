import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_percentage_error

def run_occupancy_prediction():

    df = pd.read_csv("data/occupancy_data.csv")

    df["record_number"] = range(1, len(df) + 1)

    # Split data: first 6 records for training
    # Last 3 records for testing
    train = df.iloc[:-3]
    test = df.iloc[-3:]

    X_train = train[["record_number"]]
    y_train = train["occupied_people"]

    X_test = test[["record_number"]]
    y_test = test["occupied_people"]

    # Train model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Validate prediction
    test_predictions = model.predict(X_test)

    mape = mean_absolute_percentage_error(
        y_test, test_predictions
    )

    accuracy = max(0, (1 - mape) * 100)

    print("===== OCCUPANCY MODEL VALIDATION =====")
    print("MAPE-based estimate:", round(accuracy, 2), "%")

    # Predict next 3 records
    future = pd.DataFrame({
        "record_number": range(len(df) + 1, len(df) + 4)
    })

    predictions = model.predict(future)

    result = pd.DataFrame({
        "Future_Record": [1, 2, 3],
        "Predicted_Occupancy": predictions.round(2)
    })

    print("\n===== OCCUPANCY PREDICTION =====")
    print(result)

    result.to_csv(
        "data/occupancy_predictions.csv",
        index=False
    )

    print("\nPrediction completed successfully!")

if __name__ == "__main__":
    run_occupancy_prediction()