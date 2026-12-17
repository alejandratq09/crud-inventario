# Sistema de Inventario — CRUD (Python + Streamlit)

Aplicación web para gestionar un inventario de productos con operaciones CRUD completas conectadas a PostgreSQL.

## Stack Tecnológico

- **Lenguaje:** Python 3
- **Interfaz:** Streamlit (`app.py`)
- **Base de Datos:** PostgreSQL con `psycopg2` (`database.py`)

## Funcionalidades

- **Listar productos:** Tabla con ID, nombre, descripción, precio y cantidad total registrada.
- **Crear producto:** Formulario con validación de campos obligatorios.
- **Actualizar producto:** Selección por producto y edición de datos existentes.
- **Eliminar producto:** Eliminación individual por ID desde la interfaz.

## Ejecución local

1. Crea y activa un entorno virtual e instala las dependencias:
   ```bash
   python -m venv venv
   pip install -r requirements.txt
   ```
2. Crea la base de datos `inventario_db` en PostgreSQL y ejecuta `schema.sql` para crear la tabla `productos`.
3. Ajusta `DB_CONFIG` en `database.py` con las credenciales de tu servidor PostgreSQL.
4. Ejecuta la aplicación:
   ```bash
   streamlit run app.py
   ```
