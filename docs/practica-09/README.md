Pruebas, Validacion y Presentacion del Sistema de Automatizacion de Redes

1. Objetivo de la practica
Integrar y validar el sistema de automatizacion y gestion de infraestructura de red mediante pruebas funcionales y de error sobre la API REST desarrollada con Flask, utilizando Postman para comprobar las operaciones CRUD y el manejo controlado de errores.

2. Tecnologias utilizadas
- Python 3.14.7
- Flask 3.1.3
- Postman
- JSON y pathlib
- Visual Studio Code con Git Bash
- Git y GitHub para control de versiones

3. Estructura de archivos
automatizacion-redes/
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
├── data/
│   └── dispositivos.json
├── tests/
│   └── test_gestion_datos.py
├── docs/
│   └── practica-09/
│       ├── README.md
│       └── (capturas P11-12_01 a P11-12_14)
└── requirements.txt

4. Instrucciones para instalar dependencias
1. Abre la terminal en la raiz del proyecto y activa el entorno virtual:
   - Git Bash: source .venv/Scripts/activate
   - PowerShell: .venv\Scripts\activate
2. Instala las dependencias:
pip install -r requirements.txt

5. Instrucciones para ejecutar Flask
Con el entorno virtual activo desde la raiz del repositorio, ejecuta:
python src/api/app.py
La API quedara disponible en http://127.0.0.1:5000. Deja esa terminal abierta y realiza las pruebas desde Postman o desde una segunda terminal.

6. Coleccion de Postman
Coleccion: Proyecto Integrador - Automatizacion de Redes
Direccion base: http://127.0.0.1:5000
- GET /api/dispositivos: Consulta todos los dispositivos (200).
- GET /api/dispositivos/1: Consulta un dispositivo por su id (200).
- POST /api/dispositivos: Registra un dispositivo (201).
- PUT /api/dispositivos/<id>: Actualiza un dispositivo existente (200).
- DELETE /api/dispositivos/<id>: Elimina un dispositivo (200).
Las solicitudes POST y PUT usan el encabezado Content-Type: application/json y el cuerpo en formato raw JSON.

7. Manejo de errores
- Dispositivo inexistente: devuelve 404 Not Found con un JSON de "Dispositivo no encontrado".
- Datos incompletos: devuelve 400 Bad Request indicando que los campos nombre, tipo e ip son obligatorios.
- JSON invalido: devuelve 400 Bad Request indicando que el formato de los datos es incorrecto.
- Metodo no permitido: devuelve 405 Method Not Allowed con una respuesta JSON controlada.

8. Ejemplos de solicitudes y respuestas
- Consultar todos (GET /api/dispositivos) - 200:
Devuelve la lista de dispositivos registrados en formato JSON.

- Registrar (POST /api/dispositivos) - 201:
Solicitud:
{
  "nombre": "Switch2",
  "tipo": "Switch Ethernet",
  "ip": "192.168.2.10",
  "estado": "Activo"
}
Respuesta: mensaje de registro correcto y el dispositivo creado con id 16.

- Actualizar (PUT /api/dispositivos/16) - 200:
Solicitud:
{
  "nombre": "switch2_actualizado",
  "tipo": "Switch Ethernet",
  "ip": "192.168.2.20",
  "estado": "Activo"
}
Respuesta: mensaje de actualizacion correcta y el dispositivo con los datos modificados.

- Eliminar (DELETE /api/dispositivos/16) - 200:
{
  "mensaje": "Dispositivo eliminado correctamente"
}

- No encontrado (GET /api/dispositivos/100) - 404:
{
  "error": "Dispositivo no encontrado"
}

- Datos incompletos (POST /api/dispositivos sin el campo estado) - 400:
Respuesta: JSON indicando que los campos obligatorios no estan completos.

- JSON invalido (POST /api/dispositivos con comillas simples) - 400:
Respuesta: JSON indicando que el formato de los datos es incorrecto.

- Metodo no permitido (PATCH /api/dispositivos) - 405:
Respuesta: JSON indicando que el metodo HTTP no esta permitido.

9. Tabla de pruebas
No. | Prueba | Esperado | Obtenido | Clasificacion
1 | Consultar dispositivos | 200 OK | 200 OK. Lista de dispositivos en JSON. | Exitosa
2 | Consultar dispositivo existente | 200 OK | 200 OK. Dispositivo con id 1. | Exitosa
3 | Registrar dispositivo | 201 Created | 201 Created. "Switch2" con id 16. | Exitosa
4 | Actualizar dispositivo | 200 OK | 200 OK. Id 16 actualizado a "switch2_actualizado", IP 192.168.2.20. | Exitosa
5 | Eliminar dispositivo | 200 OK o 204 | 200 OK. "Dispositivo eliminado correctamente". | Exitosa
6 | Consultar dispositivo inexistente | 404 Not Found | 404 Not Found. Id 100. | Exitosa
7 | Registrar informacion incompleta | 400 Bad Request | 400 Bad Request. | Exitosa
8 | Enviar JSON invalido | 400 Bad Request | 400 Bad Request. | Exitosa
9 | Metodo no permitido | 405 Method Not Allowed | 405 Method Not Allowed. PATCH sobre /api/dispositivos. | Exitosa

10. Evidencias de ejecucion
- 01_repositorio.png: Estructura del repositorio en Visual Studio Code.
- 02_flask_activo.png: API Flask en ejecucion en http://127.0.0.1:5000.
- 03_dispositivos.png: GET de consulta general, 200 OK.
- 04_get_individual.png: GET de dispositivo individual, 200 OK.
- 05_post_registro.png: POST de registro, 201 Created.
- 06_put_actualizado.png: PUT de actualizacion, 200 OK.
- 07_delete_dispositivo.png: DELETE de eliminacion, 200 OK.
- 08_error404.png: Error 404 controlado.
- 09_error400.png: Error 400 por datos incompletos.
- 10_error_json.png: Error 400 por JSON invalido.
- 11_error405.png: Error 405 por metodo no permitido.
- 12_tabla_pruebas.png: Tabla de pruebas.
- 13_readme.png: Vista previa del README.
- 14_repositorio_github.png: Repositorio actualizado en GitHub.

11. Conclusiones del equipo
Las pruebas con Postman permitieron comprobar que la API responde correctamente en las operaciones CRUD y que los errores se manejan de forma controlada, con mensajes JSON claros y el codigo HTTP adecuado. Todas las pruebas se clasificaron como exitosas, lo que confirma la integracion de los componentes del proyecto y deja el sistema listo para su demostracion final.