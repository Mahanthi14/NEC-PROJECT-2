import pandas as pd

def save_report(df):

    df.to_excel(
        "reports/sales_report.xlsx",
        index=False
    )