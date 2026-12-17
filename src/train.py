"""
Module: train.py
Description:
    Модуль для обучения модели машинного обучения
    Функции:
        - main - Главная функция для обучения модели
"""

from config.variables import MODEL_PATH
from src.data import load_data, preprocess_data, split_data
from src.evaluate import evaluate_model
from src.models import load_model, predict_model, save_model, train_model


def main():
    # Загрузка данных
    data = load_data()

    # Предобработка данных
    X, y = preprocess_data(data)

    # Разделение данных на обучающую и тестовую выборки
    X_train, X_test, y_train, y_test = split_data(X, y)

    # Обучение модели
    model = train_model(X_train, y_train)

    # Сохранение модели
    save_model(model, MODEL_PATH)

    # Загрузка модели (для проверки сохранения)
    model_loaded = load_model(MODEL_PATH)

    # Предсказание на тестовой выборке
    y_pred = predict_model(model_loaded, X_test)

    # Оценка модели
    evaluate_model(y_test, y_pred)


if __name__ == "__main__":
    main()
