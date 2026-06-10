import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Data Upload", layout="wide")

st.title("📂 Data Upload")

data_path = "data/raw/sales_data.csv"

if os.path.exists(data_path):
    df = pd.read_csv(data_path)

    st.success("Dataset Loaded Successfully")

    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Products", df["Product_Name"].nunique())

    st.subheader("Dataset Preview")
    st.dataframe(df.head(20), use_container_width=True)

    st.subheader("Column Names")
    st.write(list(df.columns))

else:
    st.error("sales_data.csv not found. Please run generate_dataset.py first.")