
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

st.markdown(
    """
    <h1 style='text-align: center; color: #2E8B57;'>🌍 Climate Trend Analyzer</h1>
    <p style='text-align: center; font-size:18px;'>Historical climate trends, anomaly detection, and future temperature forecasting</p>
    <hr>
    """,
    unsafe_allow_html=True
)

# Load data
anomaly_df = pd.read_csv("outputs/anomaly_tables/temperature_anomalies.csv")
forecast_df = pd.read_csv("outputs/anomaly_tables/future_temperature_forecast.csv")

# Tabs to avoid too much scrolling
chart_tab, anomaly_tab, forecast_tab = st.tabs([
    "Charts",
    "Anomalies",
    "Forecast"
])

with chart_tab:
    st.header("Climate Charts")

    st.markdown("### Historical Trends")
    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "outputs/charts/temperature_trend.png",
            caption="Temperature Trend Over Time",
            use_container_width=500
        )

    with col2:
        st.image(
            "outputs/charts/rainfall_trend.png",
            caption="Rainfall Trend Over Time",
            use_container_width=500
        )

    st.markdown("---")
    st.markdown("### Analysis and Forecast")

    col3, col4 = st.columns(2)

    with col3:
        st.image(
            "outputs/charts/correlation_heatmap.png",
            caption="Climate Feature Correlation Heatmap",
            use_container_width=500
        )

    with col4:
        st.image(
            "outputs/charts/future_temperature_forecast.png",
            caption="Future Temperature Forecast (Next 24 Months)",
            use_container_width=500
        )

with anomaly_tab:
    st.header("Temperature Anomalies")
    st.write(f"Number of anomalies found: {len(anomaly_df)}")

    st.dataframe(
        anomaly_df,
        use_container_width=True,
        height=250
    )

with forecast_tab:
    st.header("Future Temperature Prediction")

    st.dataframe(
        forecast_df,
        use_container_width=True,
        height=350
    )

