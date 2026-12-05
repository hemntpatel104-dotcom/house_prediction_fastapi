
import pandas as pd
import joblib

from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException

app = FastAPI()

# Load saved files
model = joblib.load("house_model_joblib")
features = joblib.load("house_features_joblib")
mae = joblib.load("house_mae_joblib")


# Input validation
class HouseFeatures(BaseModel):

    MedInc: float = Field(gt=0)
    HouseAge: float = Field(gt=0)
    AveRooms: float = Field(gt=0)
    AveBedrms: float = Field(gt=0)
    Population: float = Field(gt=0)
    AveOccup: float = Field(gt=0)
    Latitude: float = Field(ge=-90, le=90)
    Longitude: float = Field(ge=-180, le=180)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "California House Prediction API",
        "status": "running",
        "endpoint": "/predict"
    }


# Health endpoint
@app.get("/health")
def health():
    return {
        "status": "running",
        "model": "RandomForestRegressor",
        "features": features,
        "mae": f"${mae * 100000:,.0f}"
    }


# Prediction endpoint
@app.post("/predict")
def predict(house: HouseFeatures):

    try:

        input_data = {
            "MedInc": house.MedInc,
            "HouseAge": house.HouseAge,
            "AveRooms": house.AveRooms,
            "AveBedrms": house.AveBedrms,
            "Population": house.Population,
            "AveOccup": house.AveOccup,
            "Latitude": house.Latitude,
            "Longitude": house.Longitude
        }

        df = pd.DataFrame(
            [input_data],
            columns=features
        )

        predicted = model.predict(df)[0]

        price_usd = predicted * 100000
        error_usd = mae * 100000

        return {
            "predicted_price": f"${price_usd:,.0f}",

            "predicted_price_short":
                f"${predicted:.2f} hundred thousand",

            "estimated_error": f"±${error_usd:,.0f}",

            "estimated_range": (
                f"${max(0, price_usd - error_usd):,.0f} "
                f"to ${price_usd + error_usd:,.0f}"
            )
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )
