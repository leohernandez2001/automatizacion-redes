from pathlib import Path

from gestion_datos import (
    buscar_dispositivo,
    cargar_dispositivos,
    validar_dispositivo,
)


def main() -> None:
    ruta_json = Path(__file__).resolve().parents[1] / "data" / "dispositivos.json"
    dispositivos = cargar_dispositivos(ruta_json)

    print(f"Total de dispositivos cargados: {len(dispositivos)}")

    # Consulta de un dispositivo existente 
    dispositivo_1 = buscar_dispositivo(dispositivos, 1)
    print("\nResultado búsqueda ID 1:")
    print(dispositivo_1)
    print("¿Pasa validar_dispositivo?:", validar_dispositivo(dispositivo_1))

    # Consulta de un dispositivo inexistente 
    dispositivo_inexistente = buscar_dispositivo(dispositivos, 999)
    print("\nResultado búsqueda ID 999:")
    print(dispositivo_inexistente)

    # Prueba rápida de validación con un diccionario incompleto
    dispositivo_invalido = {
        "nombre": "Router-Prueba",
        "tipo": "Router",
        "ip": "192.168.50.1",
    }
    print("\n¿Pasa validar_dispositivo con datos incompletos?:", validar_dispositivo(dispositivo_invalido))


if __name__ == "__main__":
    main()