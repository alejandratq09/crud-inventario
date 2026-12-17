# Sistema de Inventario — CRUD (Python + Streamlit)

Aplicación web para gestionar un inventario de productos con operaciones CRUD completas conectadas a PostgreSQL.

## Stack Tecnológico

- **Lenguaje:** Python 3
- **Interfaz:** Streamlit (`app.py`)
- **Base de Datos:** PostgreSQL con `psycopg2` (`database.py`)
- **Pruebas y Contenedores:** `unittest`, `Dockerfile`, `docker-compose.yml`

## Funcionalidades

- **Listar productos:** Tabla con ID, nombre, descripción, precio y cantidad total registrada.
- **Crear producto:** Formulario con validación de campos obligatorios.
- **Actualizar producto:** Selección por producto y edición de datos existentes.
- **Eliminar producto:** Eliminación individual por ID desde la interfaz.

## Pruebas automáticas

```bash
python -m unittest discover -s tests -v
```

## Ejecución con Docker

```bash
docker compose up --build
```
*(Levanta PostgreSQL cargando `schema.sql` automáticamente y la app en `http://localhost:8501`).*

## Ejecución local sin Docker

1. Crea y activa un entorno virtual e instala las dependencias:
   ```bash
   python -m venv venv
   pip install -r requirements.txt
   ```
2. Crea la base de datos `inventario_db` en PostgreSQL y ejecuta `schema.sql` para crear la tabla `productos`.
3. Configura las variables de entorno `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` (o ajusta `DB_CONFIG` en `database.py`).
4. Ejecuta la aplicación:
   ```bash
   streamlit run app.py
   ```
