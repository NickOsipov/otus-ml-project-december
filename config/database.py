"""
Module: database.py
Description:
    Модуль для настройки подключения к базе данных PostgreSQL
"""

from sqlalchemy import create_engine

from config.variables import POSTGRES_URL

engine = create_engine(POSTGRES_URL) 
