import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np

df = pd.read_csv("data/processed/cleaned_climate_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

df["TimeIndex"] = np.arange(len(df))

X = df[["TimeIndex"]]
y = df["Temperature"]

model = LinearRegression()
model.fit(X, y)

future_index = pd.DataFrame({
    "TimeIndex": np.arange(len(df), len(df) + 24)
})

future_predictions = model.predict(future_index)

last_date = df["Date"].max()
future_dates = pd.date_range(start=last_date, periods=25, freq="ME")[1:]

forecast_df = pd.DataFrame({
    "Date": future_dates,
    "Predicted_Temperature": future_predictions
})

forecast_df.to_csv(
    "outputs/anomaly_tables/future_temperature_forecast.csv",
    index=False
)

plt.figure(figsize=(12,6))
plt.plot(df["Date"], df["Temperature"], color="blue", label="Historical Temperature")
plt.plot(
    future_dates,
    future_predictions,
    color="red",
    linestyle="--",
    linewidth=2,
    label="Predicted Future Temperature"
)

plt.title("Future Temperature Forecast (Next 24 Months)")
plt.xlabel("Year")
plt.ylabel("Temperature")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("outputs/charts/future_temperature_forecast.png")
plt.close()

print("Improved forecast created successfully")