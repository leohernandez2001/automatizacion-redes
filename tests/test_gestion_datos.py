import json
import tempfile
import unittest
from pathlib import Path

from src.gestion_datos import (
    buscar_dispositivo,
    cargar_dispositivos,
    validar_dispositivo,
)


class TestGestionDatos(unittest.TestCase):
    def setUp(self):
        """Prepara datos de prueba para cada caso."""
        self.dispositivos = [
            {
                "id": 1,
                "nombre": "Router1",
                "tipo": "Router",
                "ip": "192.168.10.1",
                "estado": "Activo",
            },
            {
                "id": 2,
                "nombre": "Switch1-T2",
                "tipo": "Switch",
                "ip": "Sin IP",
                "estado": "Activo",
            },
        ]

    # --- 5 pruebas base ---

    def test_buscar_dispositivo_existente(self):
        resultado = buscar_dispositivo(self.dispositivos, 1)
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado["nombre"], "Router1")

    def test_buscar_dispositivo_inexistente(self):
        resultado = buscar_dispositivo(self.dispositivos, 99)
        self.assertIsNone(resultado)

    def test_validar_dispositivo_correcto(self):
        dispositivo = {
            "nombre": "Router3",
            "tipo": "Router",
            "ip": "192.168.30.1",
            "estado": "Activo",
        }
        self.assertTrue(validar_dispositivo(dispositivo))

    def test_validar_dispositivo_incompleto(self):
        dispositivo = {
            "nombre": "Router3",
            "tipo": "Router",
            "ip": "192.168.30.1",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_cargar_dispositivos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"
            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(self.dispositivos, archivo, ensure_ascii=False)

            resultado = cargar_dispositivos(ruta)
            self.assertEqual(len(resultado), 2)
            self.assertEqual(resultado[0]["nombre"], "Router1")

    # --- 3 pruebas adicionales (Parte 6) ---

    def test_validar_dispositivo_nombre_vacio(self):
        dispositivo = {
            "nombre": "   ",
            "tipo": "Router",
            "ip": "192.168.20.1",
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_dispositivo_ip_vacia(self):
        dispositivo = {
            "nombre": "PC1-T2",
            "tipo": "VPCS",
            "ip": "",
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_dispositivo_tipo_campo_incorrecto(self):
        dispositivo = {
            "nombre": "Router1",
            "tipo": "Router",
            "ip": 192168101,
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))


if __name__ == "__main__":
    unittest.main()
