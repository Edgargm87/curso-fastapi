# app/models/category.py
"""
Modelo ORM de Category, representa la tabla 'categories' en la base de datos.
"""

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.base import Base

class Category(Base):
    """
    Modelo de base de datos para Categorias.

    Este modelo:
    - Mapea a la tabla "categories".
    - Cada atributo Column representa una columna en esa tabla.
    """

    __tablename__ = "categories"  # nombre de la tabla en la BD

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True, unique=True, nullable=False)
    descripcion = Column(String, nullable=True)

    # Relación 1 -> N con Item (lista de ítems que pertenecen a esta categoría)
    items = relationship("Item", back_populates="categoria")
