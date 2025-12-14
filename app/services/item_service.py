# app/services/item_service.py

"""
Capa de servicio para el recurso Item.

Aquí centralizamos la lógica de negocio y el acceso a datos para Items.
Las rutas (endpoints) llaman a estas funciones en lugar de hablar directamente
con SQLAlchemy.

Ventajas:
- Rutas más limpias.
- Lógica reutilizable (otros endpoints, tareas, etc.).
- Fácil de testear (puedes testear los servicios pasando una Session de prueba).
"""

from typing import List, Optional

from sqlalchemy.orm import Session, joinedload

from app.models.item import Item as ItemModel
from app.schemas.item import ItemCreate


def listar_items(db: Session) -> List[ItemModel]:
    """
    Devuelve todos los items almacenados en la base de datos.

    Args:
        db (Session): Sesión de base de datos.

    Returns:
        List[ItemModel]: Lista de objetos ORM.
    """
    return (db.query(ItemModel)
            .options(joinedload(ItemModel.categoria))
            .all())


def obtener_item(db: Session, item_id: int) -> Optional[ItemModel]:
    """
    Devuelve un ítem por su ID o None si no existe.

    Args:
        db (Session): Sesión de base de datos.
        item_id (int): ID del ítem a buscar.

    Returns:
        ItemModel | None: El ítem encontrado o None si no existe.
    """
    return (db.query(ItemModel)
            .options(joinedload(ItemModel.categoria))
            .filter(ItemModel.id == item_id)
            .first())


def crear_item(db: Session, item_create: ItemCreate) -> ItemModel:
    """
    Crea un nuevo ítem en la base de datos.

    Flujo:
    - Crea un ItemModel a partir de ItemCreate.
    - Lo añade a la sesión.
    - Hace commit.
    - Refresca el objeto para obtener el ID generado.

    Args:
        db (Session): Sesión de base de datos.
        item_create (ItemCreate): Datos de entrada.

    Returns:
        ItemModel: El ítem recién creado (con ID).
    """
    db_item = ItemModel(
        nombre=item_create.nombre,
        descripcion=item_create.descripcion,
        precio=item_create.precio,
        en_oferta=item_create.en_oferta,
        categoria_id=item_create.categoria_id,
    )

    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    # Carga la categoría del ítem
    _=db_item.categoria

    return db_item


def actualizar_item(
    db: Session,
    item_id: int,
    item_update: ItemCreate,
) -> Optional[ItemModel]:
    """
    Actualiza completamente un ítem existente.

    - Si el ítem no existe, devuelve None.
    - Si existe, actualiza sus campos y hace commit.

    Args:
        db (Session): Sesión de base de datos.
        item_id (int): ID del ítem a actualizar.
        item_update (ItemCreate): Nuevos datos del ítem.

    Returns:
        ItemModel | None: Ítem actualizado o None si no existe.
    """
    db_item = obtener_item(db, item_id)
    if db_item is None:
        return None

    db_item.nombre = item_update.nombre
    db_item.descripcion = item_update.descripcion
    db_item.precio = item_update.precio
    db_item.en_oferta = item_update.en_oferta

    db.commit()
    db.refresh(db_item)

    return db_item


def eliminar_item(db: Session, item_id: int) -> bool:
    """
    Elimina un ítem por ID.

    - Si existe, lo elimina y devuelve True.
    - Si no existe, devuelve False.

    Args:
        db (Session): Sesión de base de datos.
        item_id (int): ID del ítem a eliminar.

    Returns:
        bool: True si se eliminó, False si no existía.
    """
    db_item = obtener_item(db, item_id)
    if db_item is None:
        return False

    db.delete(db_item)
    db.commit()

    return True

# Función para obtener las los items de una categoría
def obtener_items_por_categoria(db: Session, categoria_id: int) -> List[ItemModel]:
    """
    Obtiene todos los items de una categoría.
    """
    return (db.query(ItemModel)
        .options(joinedload(ItemModel.categoria))
        .filter(ItemModel.categoria_id == categoria_id)
        .all())
