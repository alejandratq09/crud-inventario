# Sistema de Inventario — CRUD (Python + Streamlit)

Aplicación web de escritorio/navegador para gestionar un inventario de productos con operaciones CRUD completas conectadas a PostgreSQL.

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

1. Crea y activa un entorno virtual e instala dependencias:
   ```bash
   python -m venv venv
   pip install streamlit psycopg2-binary
   ```
2. Ajusta `DB_CONFIG` en `database.py` con los datos de tu servidor PostgreSQL y asegúrate de tener la base de datos `inventario_db` y la tabla `productos`.
3. Ejecuta la aplicación:
   ```bash
   streamlit run app.py
   ```
