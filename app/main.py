from fastapi import FastAPI
import numpy as np

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict():
    forecast = np.random.rand(7,5).tolist()
    risk = [float(np.random.rand())]

    return {
        "forecast": forecast,
        "risk": risk
    }
