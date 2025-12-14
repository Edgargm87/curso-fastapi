# app/services/auth_service.py

"""
Servicio de autenticación.

Aquí:
- simulamos un usuario "de prueba",
- validamos usuario/contraseña,
- y creamos el access token (JWT).
"""

from datetime import timedelta
from typing import Optional

from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.core.security import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    crear_access_token,
)
from app.schemas.auth import Token



# Usuario "de mentira" para el ejemplo
FAKE_USER_DB = {
    "username": "demo",
    "password": "secret",  # ⚠️ En la vida real, esto estaría hasheado en la BD
    "roles": ["admin"], # ⚠️ En la vida real, esto estaría en la BD
}


def autenticar_usuario(form_data: OAuth2PasswordRequestForm) -> Optional[Token]:
    """
    Valida las credenciales del usuario.

    - En un sistema real: buscaría en la BD y compararía contraseñas hasheadas.
    - Aquí: comparamos con FAKE_USER_DB.
    """
    username = form_data.username
    password = form_data.password

    if (
        username != FAKE_USER_DB["username"]
        or password != FAKE_USER_DB["password"]
    ):
        # Credenciales incorrectas
        return None

    # Si llega aquí, credenciales válidas: creamos token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    # En el payload metemos al menos "sub" = sujeto (username)
    access_token = crear_access_token(
        data={
            "sub": username, # sujeto (username)
            "roles": FAKE_USER_DB["roles"], # enlazamos roles al token
        },
        expires_delta=access_token_expires,
    )

    return Token(access_token=access_token, token_type="bearer")
