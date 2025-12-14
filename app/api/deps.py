# app/api/deps.py

from fastapi import Query, Header, HTTPException
from typing import Dict


def pagination_params(
    skip: int = Query(
        0,
        ge=0,
        description="Número de registros a omitir desde el inicio",
        example=0,
    ),
    limit: int = Query(
        10,
        ge=1,
        le=100,
        description="Número máximo de registros a devolver",
        example=10,
    ),
) -> Dict[str, int]:
    """
    Dependencia que encapsula parámetros de paginación.

    Se puede reutilizar en varios endpoints sin repetir la lógica
    de validación de `skip` y `limit`.
    """
    return {"skip": skip, "limit": limit}


def verify_token_header(
    x_token: str = Header(
        ...,
        description="Token de acceso enviado en el header HTTP X-Token",
        example="curso-fastapi-token",
    )
) -> None:
    """
    Dependencia que valida un token simple enviado en el header X-Token.

    En un proyecto real, aquí podrías:
    - validar JWT,
    - verificar permisos,
    - consultar un usuario en la base de datos, etc.

    Si el token no es válido, lanza HTTPException(401).
    """
    # 🔐 Ejemplo MUY simple: en la vida real esto sería más elaborado.
    if x_token != "curso-fastapi-token":
        raise HTTPException(
            status_code=401,
            detail="Token inválido. Usa el token de ejemplo: 'curso-fastapi-token'.",
        )

    # Si es válido, no devolvemos nada. Solo dejamos pasar la request.
    return
