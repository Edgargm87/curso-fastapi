# app/main.py

"""
Módulo principal de la aplicación FastAPI.

- Crea la instancia principal de FastAPI.
- Inicializa la base de datos.
- Configura middlewares (CORS, manejo de errores, logging).
- Incluye los routers versionados (API v1).
"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1.routes_item import router as items_router
from app.api.v1.routes_category import router as category_router
from app.api.v1.routes_auth import router as auth_router
from app.db.session import init_db
from app.middleware.errors import ErrorHandlingMiddleware  # Middleware de errores genérico


# -----------------------------------------------------------
# 1. Crear la aplicación principal
# -----------------------------------------------------------

app = FastAPI(
    title="Curso FastAPI – Estructura Limpia",
    version="1.0.0",
    description=(
        "API de ejemplo para practicar FastAPI con estructura modular, "
        "middleware, servicios y SQLAlchemy."
    ),
)


# -----------------------------------------------------------
# 2. Inicializar la base de datos
# -----------------------------------------------------------

# Crea las tablas si no existen (solo para el curso; en producción usar migraciones)
init_db()


# -----------------------------------------------------------
# 3. Middlewares "de clase"
# -----------------------------------------------------------

# CORS (permite llamadas desde otros orígenes, ej. frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # En producción: especificar dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware de manejo genérico de errores no controlados (Exception)
app.add_middleware(ErrorHandlingMiddleware)


# -----------------------------------------------------------
# 4. Manejador global para HTTPException
# -----------------------------------------------------------

@app.exception_handler(HTTPException)
async def custom_http_exception_handler(
    request: Request,
    exc: HTTPException,
):
    """
    Maneja TODAS las HTTPException de la app.

    En lugar del formato por defecto de FastAPI:
        { "detail": "mensaje" }

    Devolvemos un formato estándar:
        {
          "error": {
            "status": <código HTTP>,
            "message": <detalle>,
            "path": <ruta solicitada>
          }
        }
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "status": exc.status_code,
                "message": exc.detail,
                "path": str(request.url.path),
            }
        },
    )


# -----------------------------------------------------------
# 5. Middleware "funcional" (logging simple)
# -----------------------------------------------------------

@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    """
    Middleware simple para loguear cada petición.

    - Se ejecuta para cada request.
    - Llama a la siguiente capa (rutas, etc.) con call_next.
    - Después imprime método, ruta y status code.
    """
    response = await call_next(request)
    print(f"[LOG] {request.method} {request.url.path} -> {response.status_code}")
    return response


# -----------------------------------------------------------
# 6. Endpoint raíz
# -----------------------------------------------------------

@app.get("/", tags=["general"])
def read_root() -> dict:
    """
    Endpoint principal de la API.

    Sirve como comprobación rápida de que el servidor está vivo.
    """
    return {"mensaje": "Bienvenido a la API del curso FastAPI 🚀"}


# -----------------------------------------------------------
# 7. Incluir routers versionados (v1)
# -----------------------------------------------------------

# Todas las rutas definidas en routes_item.py quedarán bajo /api/v1/items/...
app.include_router(items_router,prefix="/api/v1")
app.include_router(category_router,prefix="/api/v1")
app.include_router(auth_router,prefix="/api/v1")
