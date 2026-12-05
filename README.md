# Mi estación de automatización de redes

## 1. Datos del equipo

**Integrantes:**

* Laura Valeria De La Luz Hernandez
* Leonel De La Luz Hernandez
* Marco Salazar Sanchez
* Monica Vianey Valle Lucio

**Materia:** Administración de Infraestructura Digital I

---
## Práctica 01 – Preparación de la estación de automatización

**Fecha:** 23 de septiembre de 2026  
**Estado:** Completada.

* **Herramientas configuradas:** Python, Visual Studio Code, Git, GitHub, Postman, OpenConnect GUI, Docker, GNS3 GUI, GNS3 VM y VMware Workstation.
* **Entorno de desarrollo:** Creación de carpeta de trabajo, entorno virtual y ejecución del script de prueba.
* **Control de versiones:** Configuración de identidad en Git y sincronicación del repositorio centralizado automatización-redes en GitHub.

---

## Práctica 02 – Construcción de la red simulada en GNS3

**Fecha:** 04 de octubre de 2026  
**Estado:** Completada.

* **Topología 1:** Creación de una red local básica con un switch Ethernet y dos computadoras virtuales, realizando asignación de direcciones IP y pruebas de conectividad exitosas mediante ping.
* **Topología 2:** Implementación de un entorno avanzado utilizando dispositivos Cisco virtuales con configuración de interfaces físicas y Loopback.
* **Enrutamiento dinámico:** Habilitación y verificación del protocolo OSPF en el área 0, validando las tablas de enrutamiento y la adyacencia de vecinos.

---
## Práctica 03 – Primer programa de Python para representar información de dispositivos

**Fecha:** 16 de octubre de 2026  
**Estado:** Completada.

* Se desarrolló un programa en Python capaz de representar, estructurar y mostrar información técnica de los dispositivos de la infraestructura de red simulada utilizando variables, diccionarios, listas, ciclos, condiciones y funciones.

---
## Próximo paso - Desarrollar programas que permitan procesar y automatizar información relacionada con la infraestructura de red.

---
## Práctica 04 – Exploración de comunidades, documentación y recursos de colaboración

**Fecha:** 19 de octubre de 2026  
**Estado:** Completada.

- Se consultaron recursos técnicos de Python, GitHub y redes para investigar problemas y evaluar fuentes confiables.
- Se propuso una estrategia de búsqueda para resolver un error hipotético en `dispositivos.py`.

---

## Próximo paso - Continuar desarrollando programas en Python y aplicar los recursos consultados para resolver problemas técnicos.

---
## Práctica 5 - Mi primer script en Python para la automatización de redes.

**Fecha:** 26 de octubre de 2026  
**Estado:** Completada.

En esta práctica se desarrolló un script en Python para establecer una conexión Telnet con un router en GNS3 y enviar comandos de configuración de manera automatizada. Se configuraron interfaces Loopback y el protocolo OSPF, verificando los cambios realizados en el dispositivo.

Relación con el proyecto integrador:

Esta práctica representa un avance en el desarrollo del proyecto integrador Sistema de automatización y gestión de infraestructura de red, ya que permite pasar de representar la información de los dispositivos mediante Python a interactuar directamente con ellos para enviar configuraciones y comprobar los cambios realizados.

---
## Práctica 6 - Más scripts en Python para la automatización de redes.

**Fecha:** 24 de noviembre de 2026  
**Estado:** Completada.

En esta práctica se realizaron tres topologías de red en GNS3 con diferentes escenarios de conexión. Se desarrollaron scripts en Python para automatizar el acceso a los routers mediante Telnet, consultar el estado de sus interfaces, revisar su configuración y obtener las tablas de enrutamiento. También se realizaron pruebas de conectividad para comprobar el funcionamiento de las redes y verificar que los scripts ejecutaran correctamente las operaciones.

---
## Práctica 7 - .

**Fecha:** 04 de diciembre de 2026  
**Estado:** Completada.

En esta práctica se estructuró en formato JSON **(data/dispositivos.json)** el inventario de los 13 dispositivos pertenecientes a tres topologías de red simuladas en GNS3, desarrollando en Python **(src/gestion_datos.py)** funciones para cargar, buscar y validar registros antes de integrarlos al sistema. Asimismo, se implementaron y ejecutaron 8 pruebas unitarias con unittest **(tests/test_gestion_datos.py)**, se compararon los formatos de intercambio de datos JSON, YAML y XML, y se diseñaron los endpoints principales de una API REST **(/api/dispositivos)** para la administración del inventario de red.

---
## Práctica 8 - .

**Fecha:** 04 de diciembre de 2026  
**Estado:** Completada

En esta práctica se desarrolló una API REST en Python utilizando el framework **Flask (src/api/app.py)** para administrar el inventario de dispositivos de red almacenado en **(data/dispositivos.json)**. Se implementaron los endpoints principales **(/api/dispositivos)** y **(/api/dispositivos/<id>)** con las operaciones CRUD completas mediante los métodos HTTP **GET**, **POST**, **PUT** y **DELETE**, garantizando la validación de campos obligatorios, la persistencia de cambios en el archivo JSON y la reejecución exitosa de las pruebas unitarias con `unittest` **(tests/test_gestion_datos.py)**.

---
## Práctica 9 - .

**Fecha:** 05 de diciembre de 2026  
**Estado:** Completada.

En esta práctica se integró y validó el sistema de automatización mediante pruebas funcionales y de error sobre la API REST desarrollada con **Flask (src/api/app.py)**, que administra el inventario de dispositivos almacenado en **(data/dispositivos.json)**. Con **Postman** se creó la colección *Proyecto Integrador - Automatización de Redes* y se comprobaron los endpoints **(/api/dispositivos)** y **(/api/dispositivos/<id>)** con las operaciones **GET**, **POST**, **PUT** y **DELETE**, obteniendo los códigos **200 OK** y **201 Created**. Además, se verificó el manejo controlado de errores con respuestas en JSON y los códigos **404 Not Found**, **400 Bad Request** (datos incompletos y JSON inválido) y **405 Method Not Allowed**, y se documentaron los resultados en una tabla de pruebas clasificadas como exitosas. Las evidencias y el detalle de la práctica se encuentran en **(docs/practica-09/README.md)**.
