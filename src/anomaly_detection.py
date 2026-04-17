import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/cleaned_climate_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Calculate anomaly limits
mean_temp = df["Temperature"].mean()
std_temp = df["Temperature"].std()

upper_limit = mean_temp + 2 * std_temp
lower_limit = mean_temp - 2 * std_temp

# Find anomalies
anomalies = df[
    (df["Temperature"] > upper_limit) |
    (df["Temperature"] < lower_limit)
]

# Save anomaly table
anomalies.to_csv("outputs/anomaly_tables/temperature_anomalies.csv", index=False)

# Plot anomalies
plt.figure(figsize=(12,6))
plt.plot(df["Date"], df["Temperature"], label="Temperature", color="blue")
plt.scatter(
    anomalies["Date"],
    anomalies["Temperature"],
    color="red",
    label="Anomaly",
    s=80
)

plt.axhline(upper_limit, color="orange", linestyle="--", label="Upper Limit")
plt.axhline(lower_limit, color="orange", linestyle="--", label="Lower Limit")

plt.title("Temperature Anomaly Detection")
plt.xlabel("Year")
plt.ylabel("Temperature")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("outputs/charts/temperature_anomalies.png")
plt.close()

print("Anomaly detection completed")
print(f"Number of anomalies found: {len(anomalies)}")