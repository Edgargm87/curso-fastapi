# app/api/v1/routes_category.py

"""
Rutas (endpoints) relacionadas con el recurso Category.

- Las rutas reciben y devuelven schemas Pydantic (Category, CategoryCreate).
- La lógica de negocio y de acceso a base de datos vive en services/category_service.py.
""" 

 
from app.schemas.item import Item
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.category import Category, CategoryCreate, CategoryUpdate
from app.services import category_service, item_service  


router = APIRouter(
    prefix="/categories",
    tags=["categories"],
)


@router.get("/", response_model=List[Category])
def listar_categorias(db: Session = Depends(get_db)):
    """
    Devuelve la lista de todas las categorías.
    """
    return category_service.listar_categorias(db)


@router.get("/{category_id}", response_model=Category)
def obtener_categoria(category_id: int, db: Session = Depends(get_db)):
    """
    Devuelve una categoría por ID.
    """
    categoria = category_service.obtener_categoria_por_id(db, category_id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Categoría con id {category_id} no encontrada",
        )
    return categoria


@router.post("/", response_model=Category, status_code=status.HTTP_201_CREATED)
def crear_categoria(categoria_in: CategoryCreate, db: Session = Depends(get_db)):
    """
    Crea una nueva categoría.

    Valida que no exista otra con el mismo nombre.
    """
    existente = category_service.obtener_categoria_por_nombre(db, categoria_in.nombre)
    if existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe una categoría con ese nombre",
        )

    return category_service.crear_categoria(db, categoria_in)


@router.put("/{category_id}", response_model=Category)
def actualizar_categoria(
    category_id: int,
    categoria_in: CategoryUpdate,
    db: Session = Depends(get_db),
):
    """
    Actualiza una categoría existente.
    """
    categoria = category_service.actualizar_categoria(db, category_id, categoria_in)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Categoría con id {category_id} no encontrada",
        )
    return categoria


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_categoria(category_id: int, db: Session = Depends(get_db)):
    """
    Elimina una categoría por ID.
    """
    ok = category_service.eliminar_categoria(db, category_id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se pudo eliminar la categoría con id {category_id}",
        )
    # 204 No Content → no devolvemos body
    return None


@router.get("/{category_id}/items", response_model=List[Item])
def listar_items_de_categoria(category_id: int, db: Session = Depends(get_db)):
    """
    Obtiene todos los items de una categoría.
    """
    categoria = category_service.obtener_categoria_por_id(db, category_id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se encontraron items para la categoría con id {category_id}",
        )
    items = item_service.obtener_items_por_categoria(db, category_id)
    return items     
  