# API REST con FastAPI y PostgreSQL

API REST construida con Python, FastAPI y PostgreSQL. Implementa un CRUD completo de usuarios.

## Tecnologías
- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy

## Endpoints
- GET /usuarios → obtener todos los usuarios
- POST /usuarios → crear un usuario
- PUT /usuarios/{id} → actualizar un usuario
- DELETE /usuarios/{id} → eliminar un usuario

## Cómo correrlo
1. Activar entorno virtual: `source venv/bin/activate.fish`
2. Iniciar PostgreSQL: `sudo pg_ctlcluster 16 main start`
3. Correr la API: `uvicorn main:app --reload`
4. Ver documentación: `http://127.0.0.1:8000/docs`
