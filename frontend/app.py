import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="GMM Customer Segmentation",
    page_icon="🛒",
    layout="wide"
)

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

csv_path = (
    BASE_DIR
    / "data"
    / "processed"
    / "clustered_customers.csv"
)

df = pd.read_csv(csv_path)
st.title(
    "🛒 Customer Segmentation using GMM"
)

# KPI

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Customers",
    len(df)
)

col2.metric(
    "Clusters",
    df["Cluster"].nunique()
)

col3.metric(
    "Avg Income",
    round(
        df["Annual Income (k$)"].mean(),
        2
    )
)

col4.metric(
    "Avg Spending",
    round(
        df["Spending Score (1-100)"].mean(),
        2
    )
)

tabs = st.tabs([
    "Dashboard",
    "Cluster Analysis",
    "Reports"
])

# Dashboard

with tabs[0]:

    fig = px.scatter(
        df,
        x="Annual Income (k$)",
        y="Spending Score (1-100)",
        color=df["Cluster"].astype(str)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# Cluster Analysis

with tabs[1]:

    stats = (
        df.groupby("Cluster")
        .mean(numeric_only=True)
        .round(2)
    )

    st.dataframe(
        stats,
        use_container_width=True
    )

# Reports

with tabs[2]:

    st.dataframe(
        df,
        use_container_width=True
    )

    st.download_button(
        "Download Report",
        df.to_csv(index=False),
        "clustered_customers.csv",
        "text/csv"
    )