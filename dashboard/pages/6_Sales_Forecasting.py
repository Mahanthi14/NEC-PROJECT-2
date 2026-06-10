import streamlit as st
import joblib
import pandas as pd

st.title("🔮 Sales Forecasting")

try:

    model = joblib.load(
        "models/sales_model.pkl"
    )

    st.success(
        "Model Loaded Successfully"
    )

    quantity = st.number_input(
        "Enter Quantity",
        min_value=1,
        value=5
    )

    profit = st.number_input(
        "Enter Profit",
        min_value=0,
        value=1000
    )

    if st.button(
        "Predict Sales"
    ):

        input_data = pd.DataFrame(
            [[quantity, profit]],
            columns=["Quantity", "Profit"]
        )

        prediction = model.predict(
            input_data
        )

        st.success(
            f"Predicted Sales: ₹{prediction[0]:,.2f}"
        )

except Exception as e:

    st.error(
        f"Error: {e}"
    )