import streamlit as st
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error
from xgboost import XGBRegressor

st.title("🤖 Model Training")

try:

    df = pd.read_csv(
        "data/raw/sales_data.csv"
    )

    st.success("Dataset Loaded")

    st.write(df.head())

    X = df[["Quantity", "Profit"]]
    y = df["Sales"]

    if st.button("Train Model"):

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        model = XGBRegressor(
            n_estimators=100,
            learning_rate=0.1,
            random_state=42
        )

        model.fit(
            X_train,
            y_train
        )

        predictions = model.predict(
            X_test
        )

        r2 = r2_score(
            y_test,
            predictions
        )

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        joblib.dump(
            model,
            "models/sales_model.pkl"
        )

        st.success(
            "Model Trained Successfully!"
        )

        st.metric(
            "R² Score",
            round(r2, 4)
        )

        st.metric(
            "MAE",
            round(mae, 2)
        )

except Exception as e:

    st.error(
        f"Error: {e}"
    )