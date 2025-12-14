# app/api/v1/routes_item.py

"""
Rutas (endpoints) relacionadas con el recurso Item.

- Las rutas reciben y devuelven schemas Pydantic (Item, ItemCreate).
- La lógica de negocio y de acceso a base de datos vive en services/item_service.py.
"""

from typing import List

from fastapi import APIRouter, HTTPException, Path, Depends
from sqlalchemy.orm import Session

from app.schemas.item import Item, ItemCreate
from app.db.session import get_db
from app.services import item_service  # 👈 ahora usamos la capa de servicio
from app.core.security import get_current_user, TokenData, require_permission


router = APIRouter(
    prefix="/items",
    tags=["items"],
)


@router.get(
    "/",
    response_model=List[Item],
    summary="Listar todos los ítems",
    description="Devuelve la lista completa de ítems almacenados en la base de datos.",
)
def listar_items(db: Session = Depends(get_db),
                current_user: TokenData = Depends(require_permission("items:read"))) -> List[Item]:
    """
    📂 Listar ítems

    - Obtiene una sesión de BD con `Depends(get_db)`.
    - Llama a `item_service.listar_items(db)`.
    - Devuelve la lista de modelos ORM, que FastAPI convertirá a schemas `Item`.

    Args:
        db (Session): Sesión de base de datos inyectada.
        current_user (TokenData): Usuario autenticado.

    Returns:
        List[Item]: Lista de ítems en formato de respuesta (Pydantic).
    """
    return item_service.listar_items(db)


@router.get(
    "/{item_id}",
    response_model=Item,
    summary="Obtener un ítem por ID",
    description="Busca un ítem por su ID en la base de datos y lo devuelve.",
)
def obtener_item(
    item_id: int = Path(
        ...,
        ge=1,
        description="ID del ítem (entero mayor o igual que 1)",
        example=1,
    ),
    db: Session = Depends(get_db),
) -> Item:
    """
    🔎 Obtener ítem por ID

    - Llama a `item_service.obtener_item(db, item_id)`.
    - Si no existe, lanza 404.

    Args:
        item_id (int): ID del ítem a buscar.
        db (Session): Sesión de base de datos.

    Returns:
        Item: Ítem encontrado.
    """
    db_item = item_service.obtener_item(db, item_id)

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item no encontrado")

    return db_item


@router.post(
    "/",
    response_model=Item,
    status_code=201,
    summary="Crear un nuevo ítem",
    description="Crea un nuevo ítem en la base de datos a partir de los datos enviados.",
)
def crear_item(
    item_create: ItemCreate,
    db: Session = Depends(get_db),
) -> Item:
    """
    ✨ Crear un nuevo ítem

    - Recibe un `ItemCreate` (body JSON).
    - Llama a `item_service.crear_item(db, item_create)`.
    - Devuelve el ítem creado.

    Manejo de excepciones:
    - Si hubiera un error de BD, podríamos atraparlo aquí con try/except y
      convertirlo en un `HTTPException` apropiado.

    Args:
        item_create (ItemCreate): Datos de entrada.
        db (Session): Sesión de base de datos.

    Returns:
        Item: Ítem creado.
    """
    try:
        db_item = item_service.crear_item(db, item_create)
    except Exception as exc:
        # Aquí podrías loguear el error o delegar a un middleware
        raise HTTPException(
            status_code=500,
            detail=f"Error al crear el item: {exc}",
        )

    return db_item


@router.put(
    "/{item_id}",
    response_model=Item,
    summary="Actualizar un ítem existente",
    description="Reemplaza completamente los datos de un ítem existente.",
)
def actualizar_item(
    item_id: int,
    item_update: ItemCreate,
    db: Session = Depends(get_db),
) -> Item:
    """
    ✏️ Actualizar un ítem

    - Llama a `item_service.actualizar_item(db, item_id, item_update)`.
    - Si el ítem no existe, lanza 404.
    - Si todo va bien, devuelve el ítem actualizado.

    Args:
        item_id (int): ID del ítem a actualizar.
        item_update (ItemCreate): Nuevos datos.
        db (Session): Sesión de base de datos.

    Returns:
        Item: Ítem actualizado.
    """
    try:
        db_item = item_service.actualizar_item(db, item_id, item_update)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Error al actualizar el item: {exc}",
        )

    if db_item is None:
        raise HTTPException(status_code=404, detail="Item no encontrado")

    return db_item


@router.delete(
    "/{item_id}",
    status_code=204,
    summary="Eliminar un ítem",
    description="Elimina un ítem de la base de datos por su ID.",
)
def eliminar_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: TokenData = Depends(require_permission("items:delete")), # 👈 requiere rol "admin"
) -> None:
    """
    🗑️ Eliminar un ítem

    - Llama a `item_service.eliminar_item(db, item_id)`.
    - Si devuelve False → el ítem no existía → 404.
    - Si devuelve True → se eliminó → 204 No Content.

    Args:
        item_id (int): ID del ítem a eliminar.
        db (Session): Sesión de base de datos.

    Returns:
        None
    """
    try:
        eliminado = item_service.eliminar_item(db, item_id)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Error al eliminar el item: {exc}",
        )

    if not eliminado:
        raise HTTPException(status_code=404, detail="Item no encontrado")

    return


