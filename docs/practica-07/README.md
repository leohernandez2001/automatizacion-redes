Práctica 7-8: Gestión de datos, API REST y pruebas unitarias


1. Objetivo de la práctica

Implementar la gestión estructurada de un inventario de dispositivos de red en formato JSON, desarrollar funciones de carga, búsqueda y validación en Python, validar el comportamiento del módulo mediante pruebas unitarias con *unittest*, analizar distintos formatos de intercambio de datos y diseñar la estructura de una API REST para la administración de dispositivos.

2. Descripción de los datos
  *data/dispositivos.json*

Se recolectó la información de las tres topologías de red simuladas en GNS3, integrando routers Cisco IOSv, switches Ethernet, hosts VPCS y nodos Cloud1 por cada topología, para un total de 13 registros con identificador único (id), nombre, tipo, ip, estado y metadatos descriptivos (topologia, consola y descripción)
