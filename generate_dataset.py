import pandas as pd
import random
from datetime import datetime, timedelta

products = [
    "Laptop", "Mouse", "Keyboard", "Monitor",
    "Printer", "Chair", "Table", "Desk",
    "Headphones", "Speaker"
]

categories = [
    "Technology",
    "Furniture"
]

regions = [
    "North",
    "South",
    "East",
    "West"
]

data = []

start_date = datetime(2024, 1, 1)

for i in range(200):

    order_date = start_date + timedelta(days=i)

    product = random.choice(products)

    category = random.choice(categories)

    sales = random.randint(1000, 50000)

    quantity = random.randint(1, 10)

    profit = int(sales * random.uniform(0.1, 0.3))

    region = random.choice(regions)

    data.append([
        order_date.strftime("%Y-%m-%d"),
        product,
        category,
        sales,
        quantity,
        profit,
        region
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Order_Date",
        "Product_Name",
        "Category",
        "Sales",
        "Quantity",
        "Profit",
        "Region"
    ]
)

df.to_csv(
    "data/raw/sales_data.csv",
    index=False
)

print("200 records dataset created successfully!")