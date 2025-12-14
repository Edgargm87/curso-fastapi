# app/models/item.py

"""
Modelo ORM de Item, representa la tabla 'items' en la base de datos.
"""

from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class Item(Base):
    """
    Modelo de base de datos para Items.

    Este modelo:
    - Mapea a la tabla "items".
    - Cada atributo Column representa una columna en esa tabla.
    """

    __tablename__ = "items"  # nombre de la tabla en la BD

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    descripcion = Column(String, nullable=True)
    precio = Column(Float)
    en_oferta = Column(Boolean, default=False)

    # Relación con Category

    # Este campo es una clave foránea que se refiere al ID de la categoría
    categoria_id = Column(Integer, ForeignKey("categories.id"), nullable=True)

    # Esto crea una relación bidireccional entre Item y Category
    # Es decir, que una categoría puede tener muchos items, y un item pertenece a una categoría
    categoria = relationship("Category", back_populates="items")
