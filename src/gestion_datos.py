import json
from pathlib import Path


def cargar_dispositivos(ruta):
    """Lee el archivo JSON de dispositivos y devuelve la lista cargada."""
    ruta_archivo = Path(ruta)
    if not ruta_archivo.exists():
        raise FileNotFoundError(f"No se encontró el archivo de dispositivos: {ruta_archivo}")

    with ruta_archivo.open("r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    if not isinstance(datos, list):
        raise ValueError("El contenido del archivo JSON debe ser una lista de dispositivos.")

    return datos


def buscar_dispositivo(dispositivos, identificador):
    """Busca y devuelve un dispositivo por su identificador; retorna None si no existe."""
    if not isinstance(dispositivos, list):
        return None

    for dispositivo in dispositivos:
        if isinstance(dispositivo, dict) and dispositivo.get("id") == identificador:
            return dispositivo

    return None


def validar_dispositivo(dispositivo):
    """Valida que el dispositivo sea un diccionario con campos obligatorios en texto no vacío."""
    if not isinstance(dispositivo, dict):
        return False

    campos_obligatorios = ["nombre", "tipo", "ip", "estado"]
    for campo in campos_obligatorios:
        valor = dispositivo.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return False

    return True