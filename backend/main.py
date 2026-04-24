from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

# Load model + features
model = joblib.load("../model/churn_model.pkl")
features = joblib.load("../model/features.pkl")

@app.post("/predict")
def predict(data: dict):
    try:
        df = pd.DataFrame([data])

        # Fill missing columns properly
        for col in features:
            if col not in df:
                df[col] = 0   # default numeric

        df = df[features]

        # Convert object columns to string
        for col in df.select_dtypes(include=["object"]).columns:
            df[col] = df[col].astype(str)

        prob = model.predict_proba(df)[0][1]
        churn = int(prob > 0.35)

        return {
            "churn": churn,
            "probability": float(prob)
        }

    except Exception as e:
        return {"error": str(e)}