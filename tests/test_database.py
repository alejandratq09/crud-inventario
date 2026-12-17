import importlib.util
import sys
import types
import unittest
from unittest.mock import MagicMock, patch

# Permite ejecutar pruebas unitarias en entornos donde psycopg2 no esté instalado
if importlib.util.find_spec("psycopg2") is None:
    psycopg2_stub = types.ModuleType("psycopg2")
    psycopg2_stub.Error = Exception
    psycopg2_stub.connect = MagicMock()
    sys.modules["psycopg2"] = psycopg2_stub

import database


class TestDatabaseCRUD(unittest.TestCase):
    def _mock_conn(self, fetchall_val=None, fetchone_val=None):
        cursor = MagicMock()
        cursor.fetchall.return_value = fetchall_val if fetchall_val is not None else []
        cursor.fetchone.return_value = fetchone_val
        conn = MagicMock()
        conn.cursor.return_value = cursor
        return conn, cursor

    def test_obtener_productos_retorna_lista(self):
        filas = [(1, "Teclado", "Mecánico", 120000.0, 10)]
        conn, cursor = self._mock_conn(fetchall_val=filas)
        with patch("database.obtener_conexion", return_value=conn):
            res = database.obtener_productos()
        self.assertEqual(res, filas)
        cursor.execute.assert_called_once()
        cursor.close.assert_called_once()
        conn.close.assert_called_once()

    def test_obtener_producto_por_id_consulta_parametrizada(self):
        fila = (2, "Mouse", "Inalámbrico", 60000.0, 5)
        conn, cursor = self._mock_conn(fetchone_val=fila)
        with patch("database.obtener_conexion", return_value=conn):
            res = database.obtener_producto_por_id(2)
        self.assertEqual(res, fila)
        cursor.execute.assert_called_once_with(
            "SELECT id, nombre, descripcion, precio, cantidad FROM productos WHERE id = %s;",
            (2,),
        )

    def test_crear_producto_hace_commit_y_retorna_true(self):
        conn, cursor = self._mock_conn()
        with patch("database.obtener_conexion", return_value=conn):
            ok = database.crear_producto("Monitor", "24 pulgadas", 500000.0, 3)
        self.assertTrue(ok)
        conn.commit.assert_called_once()
        cursor.close.assert_called_once()

    def test_actualizar_producto_hace_commit_y_retorna_true(self):
        conn, _ = self._mock_conn()
        with patch("database.obtener_conexion", return_value=conn):
            ok = database.actualizar_producto(1, "Teclado Pro", "RGB", 150000.0, 8)
        self.assertTrue(ok)
        conn.commit.assert_called_once()

    def test_eliminar_producto_usa_tabla_productos(self):
        conn, cursor = self._mock_conn()
        with patch("database.obtener_conexion", return_value=conn):
            ok = database.eliminar_producto(4)
        self.assertTrue(ok)
        cursor.execute.assert_called_once_with("DELETE FROM productos WHERE id = %s;", (4,))
        conn.commit.assert_called_once()

    def test_sin_conexion_retorna_valores_seguros(self):
        with patch("database.obtener_conexion", return_value=None):
            self.assertEqual(database.obtener_productos(), [])
            self.assertIsNone(database.obtener_producto_por_id(1))
            self.assertFalse(database.crear_producto("A", "", 10.0, 1))


if __name__ == "__main__":
    unittest.main()
