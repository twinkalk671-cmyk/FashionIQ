import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

def predict_revenue(monthly_sales):

    # Prepare historical revenue data
    revenue = monthly_sales["Purchase Amount (USD)"].values

    # Require at least two observations
    if len(revenue) < 2:
        return None

    # Create input and target variables
    X = np.arange(len(revenue)).reshape(-1, 1)
    y = revenue

    # Initialize the model
    model = LinearRegression()

    # Train the model
    model.fit(X, y)

    # Predict the next period
    next_month = np.array([[len(revenue)]])
    prediction = model.predict(next_month)

    return float(prediction[0])
def evaluate_model(monthly_sales):

    revenue = monthly_sales["Purchase Amount (USD)"].values

    if len(revenue) < 6:
        return None

    X = np.arange(len(revenue)).reshape(-1, 1)
    y = revenue

    split = min(int(len(X) * 0.8), len(X) - 2)

    X_train = X[:split]
    X_test = X[split:]

    y_train = y[:split]
    y_test = y[split:]

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    return mae, rmse, r2