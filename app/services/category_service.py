# app/services/category_service.py

"""
Servicio de Categorías.

Aquí va la lógica de negocio para trabajar con el modelo Category:
- listar
- obtener por id
- obtener por nombre
- crear
- actualizar
- eliminar
"""
from app.models.item import Item
from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate

def listar_categorias(db: Session) -> List[Category]:
    """
    Lista todas las categorías.
    """
    return db.query(Category).all()

def obtener_categoria_por_id(db: Session, categoria_id: int) -> Optional[Category]:
    """
    Obtiene una categoría por su ID.
    """
    return db.query(Category).filter(Category.id == categoria_id).first()

def obtener_categoria_por_nombre(db: Session, nombre: str) -> Optional[Category]:
    """
    Busca una categoría por su nombre.
    Útil para validar nombres duplicados.
    """
    return db.query(Category).filter(Category.nombre == nombre).first()


def crear_categoria(db: Session, categoria_in: CategoryCreate) -> Category:
    """
    Crea una nueva categoría en la base de datos.
    """
    categoria = Category(
        nombre=categoria_in.nombre,
        descripcion=categoria_in.descripcion,
    )

    db.add(categoria)
    db.commit()
    db.refresh(categoria)  # refresca el objeto con los datos definitivos (id, etc.)
    return categoria

def actualizar_categoria(db: Session, categoria_id: int, categoria_in: CategoryUpdate) -> Optional[Category]:
    """
    Actualiza una categoría existente.

    Si no existe, devuelve None.
    """
    categoria = obtener_categoria_por_id(db, categoria_id)
    if not categoria:
        return None

    # Solo actualizamos los campos que vienen con valor
    if categoria_in.nombre is not None:
        categoria.nombre = categoria_in.nombre
    if categoria_in.descripcion is not None:
        categoria.descripcion = categoria_in.descripcion

    db.commit()
    db.refresh(categoria)
    return categoria

def eliminar_categoria(db: Session, categoria_id: int) -> Optional[Category]:
    """
    Elimina una categoría.

    Devuelve:
    - True si se eliminó.
    - False si no existía.
    """
    categoria = obtener_categoria(db, category_id)
    if not categoria:
        return False

    # Aquí podríamos decidir si permitimos borrar categorías con items asociados.
    # De momento lo dejamos simple: borramos igual.
    db.delete(categoria)
    db.commit()
    return True


