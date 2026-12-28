"""
Module: variables.py
Description:
    Модуль для хранения глобальных переменных конфигурации
"""


import os

CONTAINER_NAME = "otus-ml-project-december"
IRIS_CLASSES = ["setosa", "versicolor", "virginica"]
MODEL_PATH = os.path.join("models", "model.joblib")

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_NAME = os.getenv("POSTGRES_DB")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "postgres")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
POSTGRES_URL = (
    f"postgresql+psycopg2://"
    f"{POSTGRES_USER}:{POSTGRES_PASSWORD}@"
    f"{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_NAME}"
)