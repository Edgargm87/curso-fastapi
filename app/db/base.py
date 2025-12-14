# app/db/base.py

"""
Módulo que define la clase Base para los modelos ORM (SQLAlchemy).

Todos los modelos de BD heredarán de esta Base.
"""

from sqlalchemy.orm import declarative_base

# Base es la clase madre para todos los modelos (tablas) de SQLAlchemy.
Base = declarative_base()

# importar todas las tablas
from app.models.item import Item # noqa: F401
from app.models.category import Category # noqa: F401

