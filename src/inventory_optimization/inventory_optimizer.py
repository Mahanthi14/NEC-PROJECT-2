def optimize_inventory(
    current_stock,
    predicted_demand
):

    reorder_quantity = max(
        predicted_demand - current_stock,
        0
    )

    return reorder_quantity