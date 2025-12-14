# app/core/security.py

"""
Configuración y utilidades básicas de seguridad:
- SECRET_KEY: clave para firmar los JWT.
- ALGORITHM: algoritmo de firma.
- ACCESS_TOKEN_EXPIRE_MINUTES: duración del token.
"""

from datetime import datetime, timedelta
from typing import Optional, List

from jose import jwt, JWTError  # python-jose
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status

# ⚠️ En producción, esta clave debe venir de variables de entorno (.env)
SECRET_KEY = "CAMBIA_ESTA_CLAVE_POR_ALGO_LARGO_Y_SECRETO"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
# Ruta donde se obtiene el token (login)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/token")


# Mapa de roles -> permisos que tiene cada rol
ROLE_PERMISSIONS: dict[str, list[str]] = {
    "admin": [
        "items:read",
        "items:create",
        "items:update",
        "items:delete",
        "categories:read",
        "categories:create",
        "categories:update",
        "categories:delete",
    ],
    "user": [
        "items:read",
        "categories:read",
    ],
    # puedes añadir más roles aquí, por ejemplo:
    # "asesor": ["items:read", "items:create"]
}


class TokenData(BaseModel):
    """
    Representa los datos mínimos que vamos a leer del token.

    Aquí podrías añadir más cosas si quieres:
    - roles: list[str]
    - oficina: str
    etc.
    """
    username: Optional[str] = None
    roles: List[str] = [] # Lista de roles del usuario


def crear_access_token(
    data: dict,
    expires_delta: Optional[timedelta] = None,
) -> str:
    """
    Crea un JWT firmado con SECRET_KEY.

    - `data` es el payload (información que queremos guardar dentro del token).
    - `expires_delta` es un timedelta opcional para la expiración.
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_token(token: str) -> dict:
    """
    Decodifica y valida un JWT.

    - Verifica la firma con SECRET_KEY.
    - Verifica la expiración ("exp").

    Si algo está mal, lanza JWTError.
    """
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return payload

def get_current_user(token: str = Depends(oauth2_scheme)) -> TokenData:
    """
    Dependencia que:
    - Extrae el token del header Authorization: Bearer ...
    - Lo decodifica y valida
    - Devuelve un TokenData con la info del usuario y roles
    """
    cred_exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudo validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = decode_token(token)
        username: str | None = payload.get("sub")
        roles: List[str] = payload.get("roles", [])
        if username is None:
            raise cred_exc
        # Devolvemos el TokenData con el username y roles
        return TokenData(username=username, roles=roles)
    except JWTError:
        # Si la firma es inválida, el token expiró, etc.
        raise cred_exc

def require_role(required_role: str):
    """
    Devuelve una dependencia que exige que el usuario tenga `required_role`.

    Uso:
    - En el endpoint: user = Depends(require_role("admin"))
    """

    def dependency(current_user: TokenData = Depends(get_current_user)) -> TokenData:
        if required_role not in current_user.roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Se requiere el rol: {required_role}",
            )
        return current_user

    return dependency

def get_permissions_from_roles(roles: list[str]) -> list[str]:
    """
    A partir de una lista de roles, devuelve la lista de permisos efectivos.

    Si un usuario tiene varios roles, se unen los permisos de todos.
    """
    permisos: set[str] = set()
    for role in roles:
        role_perms = ROLE_PERMISSIONS.get(role, [])
        permisos.update(role_perms)
    return list(permisos)


def require_permission(required_permission: str):
    """
    Devuelve una dependencia que exige que el usuario tenga `required_permission`.

    Uso:
    - En el endpoint: current_user = Depends(require_permission("items:delete"))
    """

    def dependency(current_user: TokenData = Depends(get_current_user)) -> TokenData:
        # Obtenemos todos los permisos a partir de sus roles
        user_permissions = get_permissions_from_roles(current_user.roles)

        if required_permission not in user_permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"No tienes el permiso requerido: {required_permission}",
            )

        # Si tiene el permiso, devolvemos el usuario por si el endpoint lo necesita
        return current_user

    return dependency