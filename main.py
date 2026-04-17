import os

print("Step 1: Generating dataset...")
os.system("python src/generate_dataset.py")

print("Step 2: Preprocessing data...")
os.system("python src/preprocess.py")

print("Step 3: Creating charts...")
os.system("python src/eda.py")

print("Step 4: Detecting anomalies...")
os.system("python src/anomaly_detection.py")

print("Step 5: Forecasting future temperature...")
os.system("python src/forecast.py")

print("\nProject completed successfully!")
print("Check the outputs folder for charts and tables.")