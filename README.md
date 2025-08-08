# Simple Energy Load Forecasting Model

A Python project that demonstrates a basic approach to energy load forecasting using a linear regression model. This project uses simulated historical data to predict future energy consumption based on factors like temperature and time of year.

## Features

* **Data Preparation:** The script uses the `pandas` library to load and prepare time-series data from a CSV file.

* **Machine Learning:** A simple `LinearRegression` model from `scikit-learn` is trained to identify the relationship between temperature, month, and energy consumption.

* **Predictive Analytics:** The trained model is used to generate a 5-day energy consumption forecast.

* **Modularity:** The code is well-commented and easy to understand, making it a good foundation for more complex forecasting models.

## How to Run

1. Ensure you have Python installed.

2. Install the required libraries: `pip install scikit-learn pandas`

3. Ensure the `yearly_energy_data.csv` file and the `forecaster.py` script are in the same folder.

4. Run the script from your terminal: `python forecaster.py`

## Next Steps

This is a very basic model. To make it more robust, you could:

* Add more features (e.g., day of the week, humidity).

* Use more advanced machine learning models (e.g., Random Forest or a neural network).

* Add a visualisation to plot the historical data alongside the forecast.