"""
Module: variables.py
Description:
    Модуль для хранения глобальных переменных конфигурации
"""


import os


CONTAINER_NAME = "otus-ml-project-december"
IRIS_CLASSES = ["setosa", "versicolor", "virginica"]
MODEL_PATH = os.path.join("models", "model.joblib")