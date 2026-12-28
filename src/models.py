"""
Module: model.py
Description:
    Модуль для работы с моделью машинного обучения
    Функции:
        - train_model - обучение модели
        - predict_model - предсказание с помощью модели
        - load_model - загрузка модели из файла
        - save_model - сохранение модели в файл
"""

import os

import joblib
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier


def train_model(
    X_train: pd.DataFrame, y_train: pd.Series
) -> RandomForestClassifier | GradientBoostingClassifier:
    """
    Обучение модели RandomForestClassifier

    Parameters
    ----------
    X_train : pandas.DataFrame
        Признаки обучающей выборки
    y_train : pandas.Series
        Метки классов обучающей выборки

    Returns
    -------
    model : RandomForestClassifier
        Обученная модель
    """
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    return model


def predict_model(
    model: RandomForestClassifier | GradientBoostingClassifier, X: pd.DataFrame
) -> pd.Series:
    """
    Предсказание с помощью модели RandomForestClassifier

    Parameters
    ----------
    model : RandomForestClassifier
        Обученная модель
    X : pandas.DataFrame
        Признаки для предсказания

    Returns
    -------
    y_pred : pandas.Series
        Предсказанные метки классов
    """
    y_pred = model.predict(X)
    return pd.Series(y_pred)


def save_model(model: RandomForestClassifier, file_path: str) -> None:
    """
    Сохранение модели в файл

    Parameters
    ----------
    model : RandomForestClassifier
        Обученная модель
    file_path : str
        Путь к файлу для сохранения модели
    """
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    joblib.dump(model, file_path)


def load_model(file_path: str) -> RandomForestClassifier:
    """
    Загрузка модели из файла

    Parameters
    ----------
    file_path : str
        Путь к файлу с сохраненной моделью

    Returns
    -------
    model : RandomForestClassifier
        Загруженная модель
    """
    model = joblib.load(file_path)
    return model
