import pandas as pd

# Load the generated dataset
df = pd.read_csv("data/synthetic/generated_climate_data.csv")

# Convert Date column into proper date format
df["Date"] = pd.to_datetime(df["Date"])

# Remove duplicate rows if any
df = df.drop_duplicates()

# Fill missing values if present
df["Temperature"] = df["Temperature"].fillna(df["Temperature"].mean())
df["Rainfall"] = df["Rainfall"].fillna(df["Rainfall"].mean())
df["Humidity"] = df["Humidity"].fillna(df["Humidity"].mean())
df["CO2"] = df["CO2"].fillna(df["CO2"].mean())

# Create extra useful columns
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

# Save cleaned dataset
df.to_csv("data/processed/cleaned_climate_data.csv", index=False)

print("Preprocessed data saved successfully")