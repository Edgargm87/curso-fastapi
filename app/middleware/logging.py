# app/middleware/logging.py

import time
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
from fastapi.responses import Response


class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware de logging simple:
    - Mide el tiempo de cada petición.
    - Imprime en consola método, ruta, status code y tiempo.
    """

    async def dispatch(self, request: Request, call_next) -> Response:
        inicio = time.time()

        # 👇 Dejamos pasar la request a la siguiente capa (otro middleware o la ruta)
        response = await call_next(request)

        duracion = (time.time() - inicio) * 1000  # ms
        metodo = request.method
        ruta = request.url.path
        status = response.status_code

        print(f"[MIDDLEWARE] {metodo} {ruta} -> {status} en {duracion:.2f} ms")

        return response
