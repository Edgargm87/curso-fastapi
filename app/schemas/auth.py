# app/schemas/auth.py

from pydantic import BaseModel


class Token(BaseModel):
    """
    Esquema de respuesta cuando el usuario hace login y recibe un JWT.
    """
    access_token: str
    token_type: str = "bearer"
