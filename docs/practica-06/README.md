## Práctica 6. *Más scripts en Python para la automatización de redes*

*1. Objetivo*

El objetivo de esta práctica es utilizar Python para automatizar tareas de configuración y consulta en dispositivos de red mediante conexiones Telnet. Se busca establecer comunicación con los routers, ejecutar comandos desde un script y obtener información sobre el estado de las interfaces, la configuración y las tablas de enrutamiento.

---
*2. Herramientas utilizadas*

Para realizar la práctica, se utilizaron las siguientes herramientas:

* **GNS3**: para diseñar y simular las topologías de red.
* **Cisco IOSv**: para configurar los routers.
* **VPCS**: para simular equipos finales.
* **Python 3.12**: para ejecutar los scripts de automatización.
* **Telnetlib**: biblioteca utilizada para establecer conexiones Telnet.
* **Visual Studio Code**: para desarrollar y ejecutar los scripts.
* **Git y GitHub**: para almacenar y compartir los archivos del proyecto.

---
*3. Desarrollo de las topologías*

***Topología 1. Dos routers***

En esta topología se configuraron dos routers conectados entre sí. Se asignaron direcciones IP a las interfaces correspondientes y se habilitó el acceso Telnet para permitir la comunicación con el dispositivo.

![Topología 1](evidencias/topología%201/Topologia1.png)

El script topología_1_routers.py establece una conexión con el Router 1 y ejecuta comandos para consultar el estado de las interfaces y su configuración.

*Direcciones IP principales*

| **Router 1** | GigabitEthernet 0/0 | 192.168.10.1 / 30 |
| ----- | ----- | ----- |
| **Router 2** | GigabitEthernet 0/1 | 192.168.10.2 / 30 |

***Topología 2. Red LAN***

Esta topología está formada por un router, un switch Ethernet y una PC. Se configuró una red local para permitir la comunicación entre los dispositivos.

![Topología 2](evidencias/topología%202/Topologia2.png)

El script topología_2_lan.py se concecta al Router 2 mediante Telnet y consulta el estado de sus interfaces, la configuración y la tabla de enrutamiento.

*Direcciones IP principales*

| **Router2** | GigabitEthernet 0/0 | 192.168.20.1 / 24 |
| ----- | ----- | ----- |
| **Router2** | GigabitEthernet 0/1 | 192.168.83.11 / 24 |
| **PC1** | 192.168.20.10 / 24 | 192.168.20.1 |

***Topología 3. Un router con dos redes LAN***

En esta topología se utilizó un router conectado a dos switches, cada uno con una computadora. Se configuraron dos redes LAN independientes y se realizaron pruebas para comprobar la comunicación entre los equipos.

![Topología 3](evidencias/topología%203/Topologia3.png)

El scrip topología_3_dos_redes.py permite conectarse al Router 3 mediante Telnet y consultar el estado de las interfaces, su configuración y la tabla de enrutamiento.

*Direcciones IP principales*

| **Router3** | GigabitEthernet 0/0 | 192.168.30.1 / 24 |
| ----- | ----- | ----- |
| **Router3** | GigabitEthernet 0/1 | 192.168.40.1 / 24 |
| **Router3** | GigabitEthernet 0/2 | 192.168.83.12 / 24 |
| **PC1** | 192.168.30.10 / 24 | 192.168.30.1 |
| **PC2** | 192.168.40.10 / 24 | 192.168.40.1 |

---
*4. Funcionamiento de los scripts*

Los tres scripts utilizan la biblioteca telnetlib para automatizar la comunicación con los routers.

De manera general, realizan las siguientes acciones:

  1. Definen la dirección IP y las credenciales del router.
  2. Establecen una conexión Telnet.
  3. Realizan la autenticación.
  4. Acceden al modo privilegiado.
  5. Ejecutan comandos de consulta.
  6. Reciben y muestran los resultados en la terminal.
  7. Cierran la conexión Telnet.

---
*5. Ejecución de los scripts*

Los archivos se encuentran en la carpeta *scr/practica_06/*

Para ejecutar cada script desde la terminal de Visual Studio Code se utilizan los siguientes comandos:

**Topología 1**

*py -3.12 scr/practica_06/topologia_1_routers.py*

**Topología 2**

*py -3.12 src/practica_06/topologia_2_lan.py*

**Topología 3**

*py -3.12 scr/practica_06/topologia_3_dos_redes.py*

Se utiliza Python 3.12 porque incluye la biblioteca telnetlib, necesaria para ejecutar los scripts de esta práctica.

---
*6. Pruebas realizadas*

Durante el desarrollo se realizaron pruebas de conectividad mediante comandos ping y se verificó que el puerto 23 estuviera disponible para las conexiones Telnet.

También se ejecutaron los scripts desde Visual Studio Code para comprobar que los routers respondieran correctamente a los comandos enviados y mostraran la información solicitada.

---
*7. Problemas y soluciones*

Durante la práctica se presentaron algunas dificultades:

* Compatibilidad de Python: Python 3.13 ya no incluye telnetlib en su biblioteca estándar. Se instaló y utilizó Python 3.12 para poder ejecutar los scripts.
* Conectividad con los routers: fue necesario configurar una conexión de administración medinate Cloud en GNS3 para permitir el acceso Telnet desde Windows.
* Acceso Telnet: se configuraron las líneas VTY, las contraseñas y el transporte Telnet en los routers.
* Pruebas de comunicación: se utilizaron comandos ping y Test-NetConnection para comprobar la conectividad y disponibilidad del puerto 23.

---
*8. Evidencias*

Las capturas de pantalla de las topologías, las pruebas de conectividad y la ejecución de los scripts se almacenan en la carpeta:

docs/practica_06/evidencias/

---
*9. Conclusión*

La práctica permitió comprender cómo utilizar Python para automatizar tareas en dispositivos de red mediante Tenlent. A través de las tres topologías se realizaron configuraciones y consultas en los routers, comprobando que los scripts pueden facilitar tareas que normalmente se ejecutan de forma manual. También se reforzaron los conocimientos sobre direccionamiento IP, conctividad y administración de redes.

