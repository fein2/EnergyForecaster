import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import numpy as np

# --- Step 1: Load and Prepare the Data ---
# Load the yearly energy data
df = pd.read_csv('yearly_energy_data.csv', parse_dates=['date'])

# Using temperature as the feature to predict consumption
# Capture seasonal trends for months
df['month'] = df['date'].dt.month
X = df[['temperature_c', 'month']]
y = df['consumption_kwh']


# 300 days training and remaining 65 days testing
train_size = 300
X_train, X_test = X[:train_size], X[train_size:]
y_train, y_test = y[:train_size], y[train_size:]


# Create a linear regression model
model = LinearRegression()

# Train the model using the training data
model.fit(X_train, y_train)
print("Model training complete.")


# Future forecast based on some assumed temperatures
future_dates = pd.date_range(start='2025-12-31', periods=5, freq='D') # a[aredict the next 5 days after our testing data ends
future_temperatures = np.array([20, 18, 16, 17, 15]) # Assumed temperatures for the forecast period
future_months = [12, 1, 1, 1, 1] # Corresponding months for the forecast period

future_df = pd.DataFrame({
    'temperature_c': future_temperatures,
    'month': future_months
})

# Use the trained model to predict future energy consumption
future_forecast = model.predict(future_df)

print("\n--- 5-Day Energy Consumption Forecast ---")
for i, date in enumerate(future_dates):
    print(f"Date: {date.strftime('%Y-%m-%d')}, Predicted Consumption: {future_forecast[i]:.2f} kWh")
