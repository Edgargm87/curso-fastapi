# app/db/session.py

"""
Módulo de configuración de la base de datos.

Aquí definimos:
- engine: conexión a la base de datos.
- SessionLocal: fábrica de sesiones.
- get_db: dependencia para obtener una sesión por petición.
- init_db: para crear tablas (solo en desarrollo).
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from app.db.base import Base

# URL de conexión a la base de datos.
# Para el curso, usamos un archivo SQLite en el mismo directorio.
DATABASE_URL = "sqlite:///./curso_fastapi.db"

# Engine: objeto central que sabe cómo conectarse a la BD.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # solo necesario en SQLite
)

# SessionLocal: clase fábrica de sesiones.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Session:
    """
    Dependencia de FastAPI para obtener una sesión de BD por request.

    Uso típico en rutas:
    def endpoint(db: Session = Depends(get_db)):
        ...

    - Crea la sesión.
    - La "cede" con yield.
    - La cierra al final, pase lo que pase.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """
    Crea todas las tablas en la base de datos.

    - Lee todos los modelos que heredan de Base.
    - Crea las tablas si no existen.

    Nota:
    En proyectos reales se usan migraciones (Alembic).
    Aquí lo usamos para simplificar el curso.
    """
    Base.metadata.create_all(bind=engine)
