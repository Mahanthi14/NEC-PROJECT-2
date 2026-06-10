import streamlit as st

st.title("📦 Inventory Optimization")

current_stock = st.number_input(
    "Current Stock",
    min_value=0,
    value=50
)

predicted_demand = st.number_input(
    "Predicted Demand",
    min_value=0,
    value=100
)

if st.button(
    "Optimize Inventory"
):

    reorder_quantity = max(
        predicted_demand - current_stock,
        0
    )

    st.success(
        f"Recommended Reorder Quantity: {reorder_quantity}"
    )

    if reorder_quantity == 0:
        st.info(
            "Current stock is sufficient."
        )