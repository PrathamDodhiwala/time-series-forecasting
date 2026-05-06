import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
import kagglehub
from kagglehub import KaggleDatasetAdapter

# Generate a simple time series dataset

dates = pd.date_range(start="2020-01-01", periods=36, freq="M")
data = pd.Series([i + (i % 5) * 2 for i in range(36)], index=dates)

data.plot(title="Original Time Series")
plt.xlabel("Date")
plt.ylabel("Value")
plt.show()

model = ARIMA(data, order=(1, 1, 1))
model_fit = model.fit()

forecast = model_fit.forecast(steps=12)

plt.figure(figsize=(10, 5))
plt.plot(data, label="Historical Data")
plt.plot(forecast.index, forecast, label="Forecast", color="red")
plt.title("Time Series Forecast (ARIMA)")
plt.xlabel("Date")
plt.ylabel("Value")
plt.legend()
plt.show()

df = pd.read_csv("AirPassengers.csv", parse_dates=["Date"], index_col="Date")
data = df["YourValueColumn"]
