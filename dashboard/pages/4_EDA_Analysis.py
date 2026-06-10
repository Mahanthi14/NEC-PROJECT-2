import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Exploratory Data Analysis (EDA)")

try:
    df = pd.read_csv(
        "data/raw/sales_data.csv"
    )

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # Sales Distribution
    st.subheader("Sales Distribution")

    fig1 = px.histogram(
        df,
        x="Sales",
        nbins=20,
        title="Sales Distribution"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # Product Wise Sales
    st.subheader("Product Wise Sales")

    product_sales = (
        df.groupby("Product_Name")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        product_sales,
        x="Product_Name",
        y="Sales",
        title="Product Wise Sales"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # Region Wise Sales
    st.subheader("Region Wise Sales")

    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig3 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Region Wise Sales"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

except Exception as e:
    st.error(f"Error: {e}")