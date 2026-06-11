import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student PCA Analysis",
    layout="wide"
)

df = pd.read_csv(
    r"C:\\Users\\hindu\\Desktop\\pca\\data\\processed\\transformed_data.csv"
)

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

    st.image(
        "../src/correlation_heatmap.png"
    )

    st.image(
        "../src/scree_plot.png"
    )

    st.image(
        "../src/pca_scatter.png"
    )

with tab3:

    st.download_button(
        "Download PCA Dataset",
        df.to_csv(index=False),
        "transformed_data.csv",
        "text/csv"
    )