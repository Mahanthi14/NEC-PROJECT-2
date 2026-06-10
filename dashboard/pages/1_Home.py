import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Home", layout="wide")

st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #1f2937;
}
.subtitle {
    font-size: 18px;
    color: #4b5563;
}
.card {
    padding: 22px;
    border-radius: 16px;
    background-color: #f8fafc;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.06);
}
.module-card {
    padding: 20px;
    border-radius: 14px;
    background-color: #ffffff;
    border-left: 6px solid #2563eb;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.05);
    min-height: 130px;
}
.metric-value {
    font-size: 28px;
    font-weight: 800;
    color: #2563eb;
}
.metric-label {
    font-size: 15px;
    color: #6b7280;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🏠 Intelligent Sales Forecasting Dashboard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Machine Learning based sales forecasting and inventory optimization system</div>',
    unsafe_allow_html=True
)

st.write("")

data_path = "data/raw/sales_data.csv"

if os.path.exists(data_path):
    df = pd.read_csv(data_path)

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_products = df["Product_Name"].nunique()
    total_orders = len(df)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">Total Sales</div>
            <div class="metric-value">₹{total_sales:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">Total Profit</div>
            <div class="metric-value">₹{total_profit:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">Products</div>
            <div class="metric-value">{total_products}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">Orders</div>
            <div class="metric-value">{total_orders}</div>
        </div>
        """, unsafe_allow_html=True)

else:
    st.error("sales_data.csv not found. Please run generate_dataset.py first.")

st.write("")
st.divider()

st.subheader("🎯 Project Objective")

st.write(
    "This system predicts future sales demand using Machine Learning and provides "
    "intelligent inventory recommendations to reduce stockouts and overstock situations."
)

st.divider()

st.subheader("📌 Project Modules")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="module-card">
        <h4>📂 Data Upload</h4>
        <p>Load and preview sales dataset.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="module-card">
        <h4>🧹 Data Preprocessing</h4>
        <p>Clean missing values and duplicates.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="module-card">
        <h4>📊 EDA Analysis</h4>
        <p>Analyze sales, profit and regions.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown("""
    <div class="module-card">
        <h4>🤖 Model Training</h4>
        <p>Train ML model for sales prediction.</p>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="module-card">
        <h4>📈 Sales Forecasting</h4>
        <p>Predict future sales demand.</p>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="module-card">
        <h4>📦 Inventory Optimization</h4>
        <p>Recommend reorder quantity.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.success("Dashboard is ready. Continue with Model Training and Sales Forecasting.")