import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student PCA Analysis",
    layout="wide"
)

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

csv_path = (
    BASE_DIR
    / "data"
    / "processed"
    / "transformed_data.csv"
)

df = pd.read_csv(csv_path)

st.title(
    "Student Performance PCA Dashboard"
)

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Students",
    len(df)
)

col2.metric(
    "Original Features",
    5
)

col3.metric(
    "Reduced Features",
    2
)

col4.metric(
    "Variance Preserved",
    "90%"
)

tab1,tab2,tab3 = st.tabs([
    "Dashboard",
    "Visualizations",
    "Reports"
])

with tab1:

    st.dataframe(
        df.head()
    )

with tab2:

    from pathlib import Path

    BASE_DIR = Path(__file__).resolve().parent.parent

    heatmap_path = (
    BASE_DIR
    / "outputs"
    / "correlation_heatmap.png"
)

    st.image(str(heatmap_path))

    scree_path = (
    BASE_DIR
    / "outputs"
    / "scree_plot.png"
)

    st.image(str(scree_path))

    pca_path = (
    BASE_DIR
    / "outputs"
    / "pca_scatter.png"
)

    st.image(str(pca_path))

with tab3:

    st.download_button(
        "Download PCA Dataset",
        df.to_csv(index=False),
        "transformed_data.csv",
        "text/csv"
    )