import pandas as pd
import mlflow.sklearn
import mlflow
from pydantic import BaseModel
from typing import Union
from fastapi import FastAPI, HTTPException
import os

description = """
RentCar API provides daily rental car price predictions.
**Endpoints:**
* `/predict` — Estimate rental price.
See `/docs` for request format and examples.
"""

app = FastAPI(
    title="RentCar API",
    description=description,
    version="1.0.0")

# MLflow configuration
mlflow.set_tracking_uri(os.environ['MLFLOW_TRACKING_URI'])

class PredictionFeatures(BaseModel):
    """Features for daily car rental price prediction."""
    brand: str
    mileage: Union[int, float]
    date_of_first_registration: Union[int, float]
    engine_power: Union[int, float]
    fuel: str
    paint_color: str
    car_type: str
    has_gps: bool
    has_air_conditioning: bool
    automatic: bool
    has_speed_regulator: bool
    winter_tires: bool

@app.post("/predict",tags=["Machine Learning"], response_model=dict)
async def predict(features: PredictionFeatures):
    """
    Predict rental price.
    
    **Request**: JSON with all car features.
    **Response**: `{"prediction": daily_rental_price}`
    """
    try:
        df = pd.DataFrame([features.model_dump()])
        MODEL_NAME = os.environ['MODEL_NAME']
        model = mlflow.sklearn.load_model(f"models:/{MODEL_NAME}/latest")
        prediction = model.predict(df)
        return {"prediction": float(prediction[0])}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")