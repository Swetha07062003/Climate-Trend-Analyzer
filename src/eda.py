import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/processed/cleaned_climate_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Temperature Trend
plt.figure(figsize=(12,6))
plt.plot(df["Date"], df["Temperature"], color="red")
plt.title("Temperature Trend Over Time")
plt.xlabel("Year")
plt.ylabel("Temperature")
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/charts/temperature_trend.png")
plt.close()

# Rainfall Trend
plt.figure(figsize=(12,6))
plt.plot(df["Date"], df["Rainfall"], color="green")
plt.title("Rainfall Trend Over Time")
plt.xlabel("Year")
plt.ylabel("Rainfall")
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/charts/rainfall_trend.png")
plt.close()

# Heatmap
plt.figure(figsize=(8,6))
corr = df[["Temperature", "Rainfall", "Humidity", "CO2"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Climate Variable Correlation Heatmap")
plt.tight_layout()
plt.savefig("outputs/charts/correlation_heatmap.png")
plt.close()

print("Updated charts created successfully")