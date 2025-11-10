# ai_utils/ml_tools.py
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

def analyze_csv(file_path):
    """
    Reads a CSV file and returns a simple summary.
    """
    df = pd.read_csv(file_path)
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "columns_names": list(df.columns),
        "head": df.head().to_dict()
    }

def linear_regression_predict(csv_file, target_column):
    """
    Fits a linear regression model on a CSV and returns predictions.
    Assumes all other columns are features.
    """
    df = pd.read_csv(csv_file)
    X = df.drop(columns=[target_column])
    y = df[target_column]

    model = LinearRegression()
    model.fit(X, y)
    predictions = model.predict(X)
    mse = mean_squared_error(y, predictions)

    return {
        "predictions": predictions.tolist(),
        "mse": mse
    }
