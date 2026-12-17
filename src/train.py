"""
Module: train.py
Description:
    Модуль для обучения модели машинного обучения
    Функции:
        - main - Главная функция для обучения модели
"""

from loguru import logger

from config.variables import MODEL_PATH
from src.data import load_data, preprocess_data, split_data
from src.evaluate import evaluate_model
from src.models import load_model, predict_model, save_model, train_model


def main():
    """Главная функция для обучения модели"""

    logger.info("Starting main training process...")
    logger.info("Loading data...")
    data = load_data()
    logger.info("Data loaded successfully")
    logger.debug(f"Data shape: {data.shape}")

    logger.info("Preprocessing data...")
    X, y = preprocess_data(data)

    logger.info("Splitting data into train and test sets...")
    X_train, X_test, y_train, y_test = split_data(X, y)

    logger.info("Training model...")
    model = train_model(X_train, y_train)

    logger.info("Saving model...")
    save_model(model, MODEL_PATH)

    logger.info("Loading model for verification...")
    model_loaded = load_model(MODEL_PATH)

    logger.info("Predicting on test set...")
    y_pred = predict_model(model_loaded, X_test)

    logger.info("Evaluating model...")
    evaluate_model(y_test, y_pred)


if __name__ == "__main__":
    main()
