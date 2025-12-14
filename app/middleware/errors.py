# app/middleware/errors.py

import traceback
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse


class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    """
    Middleware para manejo genérico de errores:
    - Loguea HTTPException (404, 400, etc.) sin cambiar la respuesta.
    - Atrapa cualquier otra Exception y devuelve un 500 con JSON estándar.
    """

    async def dispatch(self, request: Request, call_next):
        try:
            # Dejamos pasar la request a la siguiente capa (rutas, otros middlewares...)
            response = await call_next(request)
            return response

        except HTTPException as exc:
            # Aquí podrías loguear la excepción, pero dejamos que FastAPI la maneje
            print(f"[HTTPException] {request.method} {request.url.path} -> {exc.status_code} {exc.detail}")
            # Muy importante: volver a lanzar la excepción para que la maneje FastAPI
            raise exc

        except Exception as exc:
            # Aquí atrapamos cualquier error inesperado
            print(f"[UNHANDLED ERROR] {request.method} {request.url.path}")
            traceback.print_exc()

            # Devolvemos una respuesta JSON genérica de error
            return JSONResponse(
                status_code=500,
                content={
                    "error": {
                        "status": 500,
                        "message": "Error interno del servidor",
                        "detail": str(exc),  # en producción muchas veces NO se expone esto
                        "path": str(request.url.path),
                    }
                },
            )
