import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_percentage_error

def validate_occupancy_model():

    df = pd.read_csv("data/occupancy_data.csv")

    df["record_number"] = range(1, len(df) + 1)

    train = df.iloc[:-3]
    test = df.iloc[-3:]

    X_train = train[["record_number"]]
    y_train = train["occupied_people"]

    X_test = test[["record_number"]]
    y_test = test["occupied_people"]

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mape = mean_absolute_percentage_error(
        y_test, predictions
    )

    accuracy = max(0, (1 - mape) * 100)

    print("===== MODEL VALIDATION REPORT =====")
    print("Actual Values:", list(y_test))
    print("Predicted Values:", predictions.round(2))
    print("MAPE-based Estimate:", round(accuracy, 2), "%")

    if accuracy >= 80:
        print("Target Status: PASSED")
    else:
        print("Target Status: NOT ACHIEVED")

if __name__ == "__main__":
    validate_occupancy_model()