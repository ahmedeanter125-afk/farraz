import os
import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Farraz API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = os.getenv("MODEL_PATH", "best_single_waste_model.joblib")
model = joblib.load(MODEL_PATH)

@app.get("/")
def root():
    return {"status": "ok", "model_loaded": model is not None}