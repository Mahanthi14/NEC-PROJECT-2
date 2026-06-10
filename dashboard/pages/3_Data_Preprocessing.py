import streamlit as st
import pandas as pd

st.title("🧹 Data Preprocessing")

try:

    df = pd.read_csv(
        "data/raw/sales_data.csv"
    )

    st.subheader(
        "Original Dataset"
    )

    st.dataframe(df.head())

    st.write(
        f"Shape: {df.shape}"
    )

    st.subheader(
        "Missing Values"
    )

    missing_values = df.isnull().sum()

    st.dataframe(
        missing_values
    )

    st.write(
        f"Total Missing Values: {missing_values.sum()}"
    )

    st.subheader(
        "Duplicate Records"
    )

    duplicates = df.duplicated().sum()

    st.write(
        f"Total Duplicates: {duplicates}"
    )

    if st.button(
        "Clean Dataset"
    ):

        cleaned_df = df.drop_duplicates()

        cleaned_df = cleaned_df.dropna()

        cleaned_df.to_csv(
            "data/processed/cleaned_sales_data.csv",
            index=False
        )

        st.success(
            "Dataset Cleaned Successfully!"
        )

        st.write(
            f"New Shape: {cleaned_df.shape}"
        )

        st.dataframe(
            cleaned_df.head()
        )

except Exception as e:

    st.error(
        f"Error: {e}"
    )