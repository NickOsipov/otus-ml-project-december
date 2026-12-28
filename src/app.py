"""
Module: app.py
Description: Main application module for the project (FastAPI based)
"""

import pandas as pd
from fastapi import FastAPI
from loguru import logger

from config.variables import IRIS_CLASSES, MODEL_PATH
from src.models import load_model, predict_model

app = FastAPI()

logger.info(f"Loading model from path: {MODEL_PATH}")
MODEL = load_model(MODEL_PATH)
logger.info("Model loaded successfully")


@app.get("/")
def health_check():
    return {"status": "ok"}


@app.post("/predict")
def predict(data: dict):
    """
    Модель принимает данные в формате словаря и возвращает предсказание модели в pd.Series.
    Эндпоинт возвращает предсказание модели в формате JSON с классом в ключе "prediction".
    """
    df = pd.DataFrame([data])
    prediction = predict_model(MODEL, df)
    return {"prediction": IRIS_CLASSES[prediction.tolist()[0]]}
