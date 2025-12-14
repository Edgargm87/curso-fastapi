# app/schemas/category.py
from typing import Optional
from pydantic import BaseModel, Field

class CategoryBase(BaseModel):
    """
    Campos base de una Categoría.

    Los comparten:
    - el modelo de creación (CategoryCreate),
    - y el modelo de lectura (Category).

    NO incluye el ID, porque el ID lo maneja la BD.
    """
    nombre: str = Field(
        ...,
        min_length=3,
        max_length=50,
        example="Tecnología"
    )

    descripcion: Optional[str] = Field(
        default=None,
        max_length=200,
        example="Categoría para productos relacionados con tecnología",
    )


class CategoryCreate(CategoryBase):
    """
    Clase que representa una categoría a crear (entrada de la API).

    - El cliente NO envía el ID.
    - Reutilizamos todos los campos de CategoryBase.
    """
    pass


class CategoryUpdate(BaseModel):
    """
    Campos para actualizar una categoría.

    Todos los campos son opcionales.
    """

    nombre: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=50,
        example="Nuevo nombre de categoría",
    )
    descripcion: Optional[str] = Field(
        default=None,
        max_length=200,
        example="Nueva descripción de la categoría",
    )


class Category(CategoryBase):
    """
    Clase que representa una categoría completa (salida de la API).

    - Incluye el ID generado por la base de datos.
    - Se usa como response_model en los endpoints.
    """

    id: int = Field(
        ...,
        ge=1,
        example=1,
    )

    class Config:
        # En Pydantic v1 se usaba orm_mode = True
        # En Pydantic v2 la clave correcta es from_attributes = True.
        from_attributes = True