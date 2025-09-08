# model_api/app.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="EV Battery SOH Predictor")

# load model (expects model.joblib in same folder)
model = joblib.load("model.joblib")

class Telemetry(BaseModel):
    pack_voltage: float
    current: float
    temperature: float
    soc: float

@app.get("/")
def root():
    return {"status":"ok","service":"soh-predictor"}

@app.post("/predict")
def predict(t: Telemetry):
    X = np.array([[t.pack_voltage, t.current, t.temperature, t.soc]])
    pred = model.predict(X)[0]
    return {"soh_pred": float(pred)}
