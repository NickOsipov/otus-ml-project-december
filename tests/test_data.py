"""
Module: test_data.py
Description:
    Модуль для тестирования функций работы с данными
    Функции:
        - test_load_data - тестирование функции загрузки данных
        - test_preprocess_data - тестирование функции предобработки данных
        - test_split_data - тестирование функции разделения данных
"""

from src.data import load_data, preprocess_data, split_data


def test_load_data():
    """
    Тестирование функции загрузки данных
    """
    data = load_data()
    assert data is not None
    assert not data.empty


def test_preprocess_data():
    """
    Тестирование функции предобработки данных
    """
    data = load_data()
    X, y = preprocess_data(data)
    assert X is not None
    assert y is not None
    assert not X.empty
    assert not y.empty


def test_split_data():
    """
    Тестирование функции разделения данных
    """
    data = load_data()
    X, y = preprocess_data(data)
    X_train, X_test, y_train, y_test = split_data(X, y)
    assert X_train is not None
    assert X_test is not None
    assert y_train is not None
    assert y_test is not None
    assert not X_train.empty
    assert not X_test.empty
    assert not y_train.empty
    assert not y_test.empty
