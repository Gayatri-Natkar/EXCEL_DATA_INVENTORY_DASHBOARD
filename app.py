import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Data Analytics Dashboard", layout="wide")

st.title("📊 Excel Data Analytics Dashboard")

# ---------------------------------------------------
# FILE UPLOAD SECTION (COMPLETED)
# ---------------------------------------------------

uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded_file:

    df = pd.read_excel(uploaded_file)

    st.success("File uploaded successfully!")

    # ---------------------------------------------------
    # DATA PREVIEW SECTION (COMPLETED)
    # ---------------------------------------------------

    st.subheader("Dataset Preview")
    st.dataframe(df)

    st.subheader("Dataset Shape")
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.subheader("Column Details")
    st.write(df.dtypes)

    # ---------------------------------------------------
    # CREATE TABS FOR DASHBOARD (COMPLETED)
    # ---------------------------------------------------

    tab1, tab2, tab3 = st.tabs(["📈 Analysis", "📊 Visualizations", "🔥 Advanced"])

    # ===================================================
    # TAB 1 – ANALYSIS (STUDENTS TO COMPLETE)
    # ===================================================

    with tab1:
        st.header("Data Analysis Section")

        st.info("Students must implement KPI cards and summary statistics here.")

        # TODO:
        # 1. Create 4 KPI Cards
        # 2. Add mean, median, std calculation
        # 3. Add groupby analysis
        # 4. Add top 5 / bottom 5 logic

    # ===================================================
    # TAB 2 – VISUALIZATIONS (STUDENTS TO COMPLETE)
    # ===================================================

    with tab2:
        st.header("Visualization Section")

        st.warning("Students must implement matplotlib and seaborn graphs here.")

        # TODO:
        # 1. Bar Chart
        # 2. Pie Chart
        # 3. Histogram
        # 4. Boxplot
        # 5. Filtering before plotting

        st.subheader("Bar Chart Placeholder")
        st.empty()

        st.subheader("Pie Chart Placeholder")
        st.empty()

        st.subheader("Histogram Placeholder")
        st.empty()

    # ===================================================
    # TAB 3 – ADVANCED (STUDENTS TO COMPLETE)
    # ===================================================

    with tab3:
        st.header("Advanced Analysis")

        st.warning("Students must implement correlation heatmap and advanced filtering.")

        # TODO:
        # 1. Multi-column filtering
        # 2. Slider for numeric range
        # 3. Correlation heatmap using seaborn
        # 4. Download filtered CSV button

        st.subheader("Correlation Heatmap Placeholder")
        st.empty()

else:
    st.info("Please upload an Excel file to begin.")