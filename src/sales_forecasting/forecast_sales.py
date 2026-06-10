import joblib

def forecast(quantity, profit):

    model = joblib.load(
        "models/sales_model.pkl"
    )

    prediction = model.predict(
        [[quantity, profit]]
    )

    return prediction[0]