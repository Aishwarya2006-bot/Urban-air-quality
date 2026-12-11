import streamlit as st
import pandas as pd

from data_loader import load_data
from statistics import calculate_correlation
from clustering import perform_clustering
from forecasting import forecast_pollution

st.set_page_config(
    page_title="Urban Air Quality Engine",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Urban Air Quality Correlation Engine")

st.write(
    "Analyze the relationship between traffic, "
    "weather and air pollution."
)

st.sidebar.header("Upload Datasets")

traffic = st.sidebar.file_uploader(
    "Upload Traffic CSV", type=["csv"]
)

weather = st.sidebar.file_uploader(
    "Upload Weather CSV", type=["csv"]
)

air = st.sidebar.file_uploader(
    "Upload Air Quality CSV", type=["csv"]
)

if traffic and weather and air:

    try:
        data = load_data(traffic, weather, air)

        if data.empty:
            st.error("No matching timestamp records found.")
            st.stop()

        st.success("Datasets uploaded successfully!")

        st.subheader("Dataset Preview")
        st.dataframe(data, use_container_width=True)

        st.subheader("Correlation Analysis")
        correlation = calculate_correlation(data)
        st.dataframe(correlation)

        st.subheader("Pollution Clustering")
        clustered = perform_clustering(data)
        st.dataframe(clustered)

        st.subheader("Pollution Prediction")
        predictions = forecast_pollution(data)
        st.line_chart(
            pd.DataFrame({"Predicted PM2.5": predictions})
        )

    except Exception as e:
        st.error(f"Unable to process datasets: {e}")

else:
    st.info("Please upload all three CSV files.")

st.caption("Urban Environmental Correlation Engine")
