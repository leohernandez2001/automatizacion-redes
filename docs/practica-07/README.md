Práctica 7-8: Gestión de datos, API REST y pruebas unitarias


1. Objetivo de la práctica

Implementar la gestión estructurada de un inventario de dispositivos de red en formato JSON, desarrollar funciones de carga, búsqueda y validación en Python, validar el comportamiento del módulo mediante pruebas unitarias con *unittest*, analizar distintos formatos de intercambio de datos y diseñar la estructura de una API REST para la administración de dispositivos.

2. Descripción de los datos
  *data/dispositivos.json*

Se recolectó la información de las tres topologías de red simuladas en GNS3, integrando routers Cisco IOSv, switches Ethernet, hosts VPCS y nodos Cloud1 por cada topología, para un total de 13 registros con identificador único (id), nombre, tipo, ip, estado y metadatos descriptivos (topologia, consola y descripción)

| ID | Nombre | Topología | Tipo | Dirección IP | Estado | Contexto |
| ----- | ----- | ----- | ---- | ---- | --- | --- |
| 1 | Router1 | Topología 1 | Router | 192.168.10.1 | Activo | Cisco IOSv Gi0/0 (192.168.10.1/30 hacia Router2), Gi0/1 (192.168.83.10/24 hacia Cloud1) |
| 2 | Router2 | Topología 1 | Router | 192.168.10.2 | Activo | Cisco IOSv Gi0/0 (192.168.10.2/30 hacia Router1) |
| 3 | Cloud1 | Topología 1 | Cloud | N/A | Activo | Nodo de nube en GNS3 sin consola conectado a Router1 |
| 4 | Router2 | Topología 2  | Router | 192.168.20.1 | Activo | Cisco IOSv Gi0/0 (192.168.20.1/24 hacia Switch1) y enlace a Cloud1 |
| 5 | Switch1 | Topología 2 | Switch | Sin IP | Activo | Switch Ethernet entre Router2 y PC1 |
| 6 | PC1 | Topología 2 | VPCS | 0.0.0.0 | Activo | Host VPCS  sin IP configurada conectado a Switch1 |
| 7 | Cloud1 | Topología 2 | Cloud | N/A | Activo |Nodo de nube en GNS3 sin consola |
| 8 | Router3 | Topología 3 | Router | 192.168.30.1 | Activo | Cisco IOSv Gi0/0 (192.168.30.1/24) y Gi0/1 (192.168.40.1/24) conectado a Cloud1, Switch1 y Switch2 |
| 9 | Switch1 | Topología 3 | Switch | Sin IP | Activo | Switch Ethernet entre Router3 y PC1 |
| 10 | Switch2 | Topología 3 | Switch | Sin IP | Activo | Switch Ethernet entre Router3 y PC2 |
| 11 | PC1 | Topología 3 | VPCS | 0.0.0.0 | Activo | Host VPCS sin IP configurada conectado a Switch1 |
| 12 | PC2 | Topología 3 | VPCS | 0.0.0.0 | Activo | Host VPCS sin IP configurada conectado a Switch2 |
| 13 | Cloud1 | Topología 3 | Cloud | N/A | Activo | Nodo de nube en GNS3 sin consola |

3. Exploración y comparación de formatos (JSON, YAML y XML)



4. Funciones desarrolladas en *scr/gestion_datos.py*

5. Pruebas unitarias en *tests/test_gestion_datos.py*

6. Comandos ejecutados y Resultados obtenidos

7. Conceptos fundamentales de API REST

8. Diseño de endpoints (/api/dispositivos)

| Método | Endpoint | Qué recibe | Qué operación realiza | Qué respuesta se espera | Código HTTP |
| ------ | -------- | ---------- | --------------------- | ----------------------- | ----------- |
| GET | /api/dispositivos | Nada | Obtiene y devuelve la lista completa de dispositivos registrados | Lista en formato JSON con todos los dispositivos | 200 OK |
| GET | /api/dispositivos/1 | Parámetro `id` en la ruta (ej. `1`) | Busca el dispositivo correspondiente a ese `id` | Objeto JSON del dispositivo o mensaje de error si no existe | 200 OK / 404 Not Found |
| POST | /api/dispositivos | Cuerpo JSON con datos del dispositivo (`nombre`, `tipo`, `ip`, `estado`, etc.) | Valida los campos obligatorios y agrega el nuevo dispositivo al inventario | Objeto JSON del dispositivo creado o detalle de validación | 201 Created / 400 Bad Request |
| PUT | /api/dispositivos/1 | Parámetro `id` en la ruta y cuerpo JSON con campos actualizados | Localiza el dispositivo por `id`, valida los datos y actualiza su información | Objeto JSON del dispositivo actualizado o error si no existe / es inválido | 200 OK / 400 Bad Request / 404 Not Found |
| DELETE | /api/dispositivos/1 | Parámetro `id` en la ruta | Busca el dispositivo por `id` y lo elimina del inventario | Confirmación de eliminación o mensaje de error si no existe | 200 OK / 404 Not Found |

9. Conclusiones
