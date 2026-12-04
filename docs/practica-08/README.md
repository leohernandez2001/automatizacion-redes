API REST con Flask para Gestion de Dispositivos de Red

1. Objetivo de la API
Desarrollar una API REST con Flask que permita consultar, registrar, actualizar y eliminar dispositivos de red almacenados en data/dispositivos.json mediante solicitudes HTTP y formato JSON.

2. Tecnologias utilizadas
- Python 3.14.7
- Flask 3.1.3
- JSON y pathlib
- unittest para pruebas unitarias
- Git y GitHub para control de versiones

3. Estructura de archivos
automatizacion-redes-nuevo/
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
├── data/
│   └── dispositivos.json
├── tests/
│   └── test_gestion_datos.py
├── docs/
│   └── practica-08/
│       └── README.md
└── requirements.txt

4. Instrucciones para instalar dependencias
1. Abre la terminal en la raiz del proyecto y activa el entorno virtual:
.venv\Scripts\activate
2. Instala las dependencias:
pip install -r requirements.txt
(O instala Flask con pip install Flask y actualiza con pip freeze > requirements.txt).

5. Instrucciones para ejecutar Flask
Con el entorno virtual activo desde la raiz del repositorio, ejecuta:
python src/api/app.py
La API quedara disponible en http://127.0.0.1:5000

6. Descripcion de cada endpoint
- GET /: Verifica que el servidor Flask este funcionando.
- GET /api/dispositivos: Devuelve la lista completa de dispositivos registrados (200).
- GET /api/dispositivos/<int:id>: Busca y devuelve un dispositivo por su id (200), o retorna error 404 si no existe.
- POST /api/dispositivos: Valida el JSON y los campos obligatorios (nombre, tipo, ip, estado), asigna un nuevo id, guarda en dispositivos.json y devuelve 201 (o 400 si hay datos invalidos o faltantes).
- PUT /api/dispositivos/<int:id>: Valida los datos enviados y actualiza un dispositivo existente por su id (200), o devuelve 400 o 404 segun corresponda.
- DELETE /api/dispositivos/<int:id>: Elimina el dispositivo con el id indicado y guarda el cambio (200), o devuelve 404 si no se encuentra.

7. Explicacion de las operaciones CRUD
- Create (POST): Agrega un nuevo dispositivo al archivo JSON.
- Read (GET): Consulta todos los dispositivos o uno especifico por su identificador.
- Update (PUT): Reemplaza los campos editables de un dispositivo existente.
- Delete (DELETE): Quita un dispositivo del registro y guarda el archivo actualizado.

8. Ejemplos de solicitudes y respuestas
- Consultar todos (GET /api/dispositivos) - 200:
[
  {
    "id": 1,
    "nombre": "Router1",
    "tipo": "Router",
    "ip": "192.168.10.1",
    "estado": "Activo"
  }
]

- Registrar (POST /api/dispositivos) - 201:
Solicitud:
{
  "nombre": "Router-R3",
  "tipo": "Router",
  "ip": "192.168.1.5",
  "estado": "Activo"
}
Respuesta:
{
  "mensaje": "Dispositivo registrado correctamente",
  "dispositivo": {
    "id": 5,
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Activo"
  }
}

- Actualizar (PUT /api/dispositivos/5) - 200:
Solicitud:
{
  "nombre": "Router-R3",
  "tipo": "Router",
  "ip": "192.168.1.5",
  "estado": "Inactivo"
}
Respuesta:
{
  "mensaje": "Dispositivo actualizado correctamente",
  "dispositivo": {
    "id": 5,
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Inactivo"
  }
}

- Eliminar (DELETE /api/dispositivos/5) - 200:
{
  "mensaje": "Dispositivo eliminado correctamente"
}

- No encontrado (GET /api/dispositivos/999) - 404:
{
  "error": "Dispositivo no encontrado"
}

9. Evidencias de ejecucion
- Inicio del servidor Flask en http://127.0.0.1:5000 y comprobacion de rutas GET, POST, PUT y DELETE.
- Persistencia verificada en data/dispositivos.json antes y despues de reiniciar la aplicacion.
- Pruebas unitarias ejecutadas con python -m unittest discover -s tests -v con resultado satisfactorio.

10. Conclusiones del equipo
Flask permitio exponer la gestion de data/dispositivos.json mediante una API REST clara, estandarizando el intercambio de datos en JSON y conservando los cambios en disco. Contar con endpoints CRUD y validar las funciones existentes con pruebas unitarias facilita la integracion y el mantenimiento automatizado de la informacion de red.