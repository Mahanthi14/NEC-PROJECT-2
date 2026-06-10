import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Reports", layout="wide")

st.title("📈 Business Reports Dashboard")

data_path = "data/raw/sales_data.csv"

if not os.path.exists(data_path):
    st.error("sales_data.csv not found. Please run generate_dataset.py first.")
else:
    df = pd.read_csv(data_path)

    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", f"₹{df['Sales'].sum():,.0f}")
    col2.metric("Total Profit", f"₹{df['Profit'].sum():,.0f}")
    col3.metric("Total Orders", len(df))
    col4.metric("Products", df["Product_Name"].nunique())

    st.divider()

    # Monthly Sales Trend
    monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()

    fig1 = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Category and Region charts
    col5, col6 = st.columns(2)

    with col5:
        category_sales = df.groupby("Category")["Sales"].sum().reset_index()

        fig2 = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            title="Category-wise Sales"
        )

        st.plotly_chart(fig2, use_container_width=True)

    with col6:
        region_sales = df.groupby("Region")["Sales"].sum().reset_index()

        fig3 = px.pie(
            region_sales,
            names="Region",
            values="Sales",
            title="Region-wise Sales"
        )

        st.plotly_chart(fig3, use_container_width=True)

    # Profit Distribution
    fig4 = px.histogram(
        df,
        x="Profit",
        nbins=20,
        title="Profit Distribution"
    )

    st.plotly_chart(fig4, use_container_width=True)

    st.divider()

    # Business Insights
    st.subheader("💡 Business Insights")

    top_category = category_sales.sort_values(by="Sales", ascending=False).iloc[0]
    top_region = region_sales.sort_values(by="Sales", ascending=False).iloc[0]
    best_month = monthly_sales.sort_values(by="Sales", ascending=False).iloc[0]

    st.success(f"Top Performing Category: {top_category['Category']} with ₹{top_category['Sales']:,.0f} sales")
    st.success(f"Best Region: {top_region['Region']} with ₹{top_region['Sales']:,.0f} sales")
    st.success(f"Highest Sales Month: {best_month['Month']} with ₹{best_month['Sales']:,.0f} sales")

    st.divider()

    # Download CSV Report
    csv = df.to_csv(index=False)

    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv,
        file_name="sales_business_report.csv",
        mime="text/csv"
    )