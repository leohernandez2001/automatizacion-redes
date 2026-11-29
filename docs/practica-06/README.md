## Práctica 6. *Más scripts en Python para la automatización de redes*

*1. Objetivo*

El objetivo de esta práctica es utilizar Python para automatizar tareas de configuración y consulta en dispositivos de red mediante conexiones Telnet. Se busca establecer comunicación con los routers, ejecutar comandos desde un script y obtener información sobre el estado de las interfaces, la configuración y las tablas de enrutamiento.

*2. Herramientas utilizadas*

Para realizar la práctica se utilizaron las siguientes herramientas:

* **GNS3**: para diseñar y simular las topologías de red.
* **Cisco IOSv**:
* **VPCS**:
* **Python 3.12**:
* **Telnetlib**:
* **Visual Studio Code**:
* **Git y GitHub**:

*3. Desarrollo de las topologías*

***Topología 1. Dos routers***

En esta topología se configuraron dos routers conectados entre sí. Se asignaron direcciones IP a las interfaces correspondientes y se habilitó el acceso Telnet para permitir la comunicación con el dispositivo.

El script topología_1_routers.py establece una conexión con el Router 1 y ejecuta comandos para consultar el estado de las interfaces y su configuración.

*Direcciones IP principales*

| **Router 1** | GigabitEthernet 0/0 | 192.168.10.1 / 30 |
| ----- | ----- | ----- |
| **Router 2** | GigabitEthernet 0/1 | 192.168.10.2 / 30 |

