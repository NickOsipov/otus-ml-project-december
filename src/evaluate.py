"""
Module: evaluate.py
Description:
    Модуль для оценки модели машинного обучения
    Функции:
        - evaluate_model - оценка модели по точности
"""

import pandas as pd
from sklearn.metrics import accuracy_score


def evaluate_model(y_test: pd.Series, y_pred: pd.Series) -> float:
    """
    Оценка модели по точности

    Parameters
    ----------
    model : sklearn.base.BaseEstimator
        Обученная модель
    y_test : pandas.Series
        Метки классов тестовой выборки
    y_pred : pandas.Series
        Предсказанные метки классов тестовой выборки

    Returns
    -------
    accuracy : float
        Точность модели на тестовой выборке
    """
    accuracy = accuracy_score(y_test, y_pred)
    return accuracy
