# app/schemas/item.py
from typing import Optional
from pydantic import BaseModel, Field
from app.schemas.category import Category


class ItemBase(BaseModel):
    """
    Campos base de un Item.

    Los comparten tanto:
    - el modelo de creación (ItemCreate),
    - como el modelo de lectura (Item).

    NO incluye el ID, porque el ID lo maneja la BD.
    """
    nombre: str = Field(
        ...,
        min_length=3,              # al menos 3 caracteres
        max_length=50,             # como máximo 50
        example="Teclado mecánico"
    )
    descripcion: Optional[str] = Field(
        default=None,
        max_length=200,
        example="Descripción opcional del item"
    )
    precio: float = Field(
        ...,
        gt=0,                      # gt = greater than → precio > 0
        example=10.0
    )
    en_oferta: bool = Field(
        default=False,
        example=False
    )

    # Agrangamos el objeto Category
    categoria_id: Optional[int] = Field(
        default=None,
        ge=1,
        example=1,
        description="ID de la categoría a la que pertenece el ítem (opcional).",
    )


class ItemCreate(ItemBase):
    """
    Clase que representa un item a crear (entrada de la API).

    - El cliente NO envía el ID.
    - Reutilizamos todos los campos de ItemBase.
    """
    pass


class Item(ItemBase):
    """
    Clase que representa un item completo (salida de la API).

    - Incluye el ID generado por la base de datos.
    - Se usa como response_model en los endpoints.
    """
    id: int = Field(
        ...,
        ge=1,                      # id >= 1
        example=1
    )

    # Agrangamos el objeto Category
    categoria: Optional[Category] = None

    class Config:
        # En Pydantic v1 se usaba orm_mode = True
        # En Pydantic v2 la clave correcta es from_attributes = True.
        from_attributes = True
