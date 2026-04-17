import pandas as pd
import numpy as np

np.random.seed(42)

dates = pd.date_range(start="2000-01-01", end="2024-12-31", freq="M")

rows = []

for date in dates:
    year = date.year
    month = date.month

    base_temp = 25 + (year - 2000) * 0.03
    seasonal_temp = 5 * np.sin((2 * np.pi * month) / 12)
    temperature = base_temp + seasonal_temp + np.random.normal(0, 1)

    rainfall = 100 + 40 * np.sin((2 * np.pi * (month - 3)) / 12)
    rainfall += np.random.normal(0, 10)

    humidity = 60 + 15 * np.sin((2 * np.pi * month) / 12)
    humidity += np.random.normal(0, 5)

    co2 = 370 + (year - 2000) * 2.5 + np.random.normal(0, 1)

    rows.append([date, temperature, rainfall, humidity, co2])

climate_df = pd.DataFrame(
    rows,
    columns=["Date", "Temperature", "Rainfall", "Humidity", "CO2"]
)

# Add some abnormal climate values
climate_df.loc[50, "Temperature"] += 8
climate_df.loc[120, "Rainfall"] -= 60

climate_df.to_csv("data/synthetic/generated_climate_data.csv", index=False)

print("Synthetic climate dataset created successfully")