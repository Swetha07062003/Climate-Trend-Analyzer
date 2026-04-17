# Climate Trend Analyzer

A Python-based data science project that analyzes historical climate data to identify long-term temperature and rainfall trends, detect unusual climate anomalies, and forecast future temperature changes. This project was built using Python, Pandas, Matplotlib, Scikit-learn, and an interactive Streamlit dashboard.

# Project Objective

The objective of this project is to analyze climate variables such as temperature, rainfall, humidity, and CO₂, understand long-term environmental changes, detect abnormal climate conditions, forecast future temperature trends, and present results through an interactive dashboard.

# Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Streamlit

# Project Structure

```text
Climate-Trend-Analyzer/
│
├── app/
│   └── app.py
├── data/
│   ├── processed/
│   └── synthetic/
├── outputs/
│   ├── charts/
│   └── anomaly_tables/
├── images/
│   ├── dashboard1.png
│   ├── dashboard2.png
│   ├── dashboard3.png
│   └── dashboard4.png
├── src/
│   ├── generate_dataset.py
│   ├── analyze_trends.py
│   ├── detect_anomalies.py
│   └── forecast_temperature.py
├── README.md
├── requirements.txt
└── main.py
```

# Features

* Synthetic climate dataset generation
* Temperature trend analysis
* Rainfall trend analysis
* Correlation heatmap
* Temperature anomaly detection
* Future temperature forecasting
* Interactive Streamlit dashboard

# How to Run the Project

1. Activate the virtual environment:

```powershell
venv\Scripts\activate
```

2. Generate the climate dataset:

```powershell
python src/generate_dataset.py
```

3. Run climate trend analysis:

```powershell
python src/analyze_trends.py
```

4. Run anomaly detection:

```powershell
python src/detect_anomalies.py
```

5. Run future temperature forecast:

```powershell
python src/forecast_temperature.py
```

6. Launch the Streamlit dashboard:

```powershell
streamlit run app/app.py
```

# Streamlit Dashboard

This project includes a fully interactive dashboard created using Streamlit. The dashboard contains climate charts, anomaly tables, forecast tables, and separate tabs for easier navigation.

# Dashboard Screenshots
## Main Dashboard View 1
![Dashboard 1](images/Dashboard1.png)

## Main Dashboard View 2
![Dashboard 2](images/Dashboard2.png)

## Main Dashboard View 3
![Dashboard 3](images/Dashboard3.png)

## Main Dashboard View 4
![Dashboard 4](images/Dashboard4.png)

# Generated Graphs

## Temperature Trend
![Temperature Trend](images/temperature_trend.png)

## Rainfall Trend
![Rainfall Trend](images/rainfall_trend.png)

## Correlation Heatmap
![Correlation Heatmap](images/correlation_heatmap.png)

## Future Temperature Forecast
![Forecast](images/future_temperature_forecast.png)

## Temperature Anomalies
![Anomalies](images/temperature_anomalies.png)

## Anomaly Detection Output

The project detects unusual temperature values and saves them in:

```text
outputs/anomaly_tables/temperature_anomalies.csv
```

## Forecast Output

The future temperature predictions are saved in:

```text
outputs/anomaly_tables/future_temperature_forecast.csv
```

# Sample Insights

* Temperature gradually increases over the years
* Rainfall shows seasonal fluctuations
* Higher CO₂ values are associated with increasing temperature
* Unusual temperature values are automatically detected as anomalies
* Future forecasts indicate a continued rise in temperature

# Future Improvements

* Add real climate datasets from NASA or Kaggle
* Compare multiple cities or regions
* Integrate live weather APIs
* Improve the dashboard with filters and interactivity
* Use advanced forecasting methods such as ARIMA or LSTM

# Author

Swetha K

