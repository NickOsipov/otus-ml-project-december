"""
Module: data.py
Description:
    Модуль для работы с данными
    Функции:
        - load_data - загрузка данных iris dataset из sklearn
        - preprocess_data - предобработка данных
        - split_data - разбиение данных на обучающую и тестовую выборки
"""

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split


def load_data() -> pd.DataFrame:
    """
    Загрузка данных iris dataset из sklearn
    Parameters
    ----------
    None

    Returns
    -------
    df : pandas.DataFrame
        Датафрейм с признаками и метками классов
    """
    data = load_iris()
    df = pd.DataFrame(data.data, columns=data.feature_names)
    df["target"] = data.target
    df = df.rename(columns=lambda x: x.replace(" (cm)", "").replace(" ", "_"))
    print(df.head())
    return df


def preprocess_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """
    Предобработка данных
    Parameters
    ----------
    df : pandas.DataFrame
        Датафрейм с признаками и метками классов

    Returns
    -------
    X : pandas.DataFrame
        Признаки
    y : pandas.Series
        Метки классов
    """
    X = df.drop(columns=["target"])
    y = df["target"]
    return X, y


def split_data(
    X: pd.DataFrame, y: pd.Series, test_size=0.2, random_state=42
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """
    Разбиение данных на обучающую и тестовую выборки

    Parameters
    ----------
    X : pandas.DataFrame
        Признаки
    y : pandas.Series
        Метки классов
    test_size : float, optional
        Доля тестовой выборки (по умолчанию 0.2)
    random_state : int, optional
        Случайное состояние для воспроизводимости (по умолчанию 42)

    Returns
    -------
    X_train : pandas.DataFrame
        Признаки обучающей выборки
    X_test : pandas.DataFrame
        Признаки тестовой выборки
    y_train : pandas.Series
        Метки классов обучающей выборки
    y_test : pandas.Series
        Метки классов тестовой выборки
    """

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    return X_train, X_test, y_train, y_test
