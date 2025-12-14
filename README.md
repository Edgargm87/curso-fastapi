# 🚀 Curso FastAPI – Arquitectura Limpia & Modular

Este proyecto es una implementación de referencia para construir APIs REST profesionales utilizando **FastAPI** y **Python**. El objetivo es demostrar patrones de diseño escalables, seguridad robusta y una estructura de carpetas mantenible.

## 🏗 Arquitectura del Proyecto

El proyecto sigue una **Arquitectura en Capas (Layered Architecture)** para separar responsabilidades y facilitar el testing y mantenimiento.

```mermaid
graph TD
    Client["Cliente (Frontend/Postman)"] -->|HTTP Request| API["Capa API (Rutas/Endpoints)"]
    API -->|Valida Datos| Schema["Schemas (Pydantic)"]
    API -->|Llama a| Service["Capa de Servicio (Lógica de Negocio)"]
    Service -->|Usa| Model["Modelos ORM (SQLAlchemy)"]
    Service -->|Consulta| DB[("Base de Datos")]
```

### Estructura de Directorios

```text
app/
├── api/            # 🌐 Capa de Presentación (Endpoints)
│   └── v1/         # Versionado de API
├── core/           # ⚙️ Configuración central (Seguridad, Settings)
├── services/       # 🧠 Lógica de Negocio Pura (agnóstica de HTTP)
├── models/         # 🗄️ Modelos de Base de Datos (SQLAlchemy)
├── schemas/        # 📦 Esquemas de Datos (Pydantic)
├── db/             # 🔌 Conexión y Sesión de Base de Datos
└── middleware/     # 🛡️ Middlewares (Logging, Error Handling)
```

## 🔐 Conceptos Clave Aplicados

### 1. **Clean Architecture (Separación de Intereses)**
- **Rutas (`app/api`):** Solo manejan la entrada HTTP y la respuesta. No contienen lógica de negocio.
- **Servicios (`app/services`):** Aquí reside la lógica. Son funciones puras de Python que pueden ser reutilizadas por otros componentes o tests.
- **Modelos vs Schemas:** Separación estricta entre la representación de la BD (`models`) y lo que ve el cliente (`schemas` Pydantic v2).

### 2. **Seguridad Robusta (RBAC)**
Implementación de autenticación y autorización moderna:
- **JWT (JSON Web Tokens):** Para autenticación `stateless`.
- **Role-Based Access Control (RBAC):** Sistema de permisos granular.
    - Decoradores personalizados como `@require_permission("items:delete")`.
    - Roles definidos (`admin`, `user`) con permisos específicos.

### 3. **Inyección de Dependencias**
Uso intensivo del sistema de DI de FastAPI para:
- Gestionar sesiones de base de datos (`get_db`).
- Inyectar el usuario autenticado (`get_current_user`).
- Validar permisos en tiempo de ejecución.

### 4. **Manejo de Errores Profesional**
- Middleware global para atrapar excepciones no controladas.
- Handlers personalizados (`HTTPException`) que devuelven respuestas JSON estandarizadas.

## 🛠 Tecnologías

- **FastAPI**: Framework web moderno y rápido.
- **SQLAlchemy 2.0**: ORM para interactuar con la base de datos.
- **Pydantic v2**: Validación de datos ultrarrápida.
- **Uvicorn**: Servidor ASGI de alto rendimiento.

## 🚀 Cómo Correr el Proyecto

1. **Instalar dependencias:**
   ```bash
   pip install -r app/requirements.txt
   ```

2. **Ejecutar el servidor de desarrollo:**
   ```bash
   uvicorn app.main:app --reload
   ```

3. **Explorar la documentación:**
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - ReDoc: `http://127.0.0.1:8000/redoc`

---
*Hecho por [Edgar Gonzalez](https://github.com/Edgargm87)*
