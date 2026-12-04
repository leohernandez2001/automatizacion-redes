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

Representación de un dispositivo (Router1)

**JSON**

{

   "id": 1,
  
   "nombre": "Router1",
  
   "tipo": "Router",
  
   "ip": "192.168.10.1",
  
   "estado": "Activo",
  
   "topologia": "Topologia 1"
   
}

**YAML**

 id: 1
 
 nombre: Router1
 
 tipo: Router
 
 ip: 192.168.10.1
 
 estado: Activo
 
 topologia: Topologia 1
 

**XML**

 <dispositivo>
  
   <id>1</id>
   
   <nombre>Router1</nombre>
   
   <tipo>Router</tipo>
   
   <ip>192.168.10.1</ip>
   
   <estado>Activo</estado>
   
   <topologia>Topologia 1</topologia>
   
 </dispositivo>

Comparación y formato elegido
* *JSON*:Ligero, fácil de leer y nativo para el intercambio de datos en aplicaciones web y APIs REST. En Python se procesa de forma directa con el módulo estándar json.
* *YAML*: Muy limpio visualmente al apoyarse en la indentación y reducir puntuación, aunque un error de sangría puede pasar desapercibido fácilmente.
* *XML*: Estructurado mediante etiquetas de apertura y cierre, útil para esquemas complejos o sistemas heredados, pero más extenso y pesado en sintaxis.
* *Elección para el proyecto*:Se selecciona JSON porque facilita la lectura y escritura desde Python y encaja de forma natural con el diseño de la API REST del proyecto.


4. Funciones desarrolladas en *scr/gestion_datos.py*

*cargar_dispositivos(ruta):* Verifica que el archivo exista, lo lee en codificación UTF-8, parsea el contenido con json.load() y valida que la estructura principal sea una lista de dispositivos.

*buscar_dispositivo(dispositivos, identificador):* Recorre la colección de dispositivos y devuelve el diccionario cuyo campo id coincide con identificador; si no encuentra coincidencias, retorna None.

*validar_dispositivo(dispositivo):* Comprueba que el objeto sea un diccionario y que los campos obligatorios (nombre, tipo, ip y estado) existan, sean cadenas de texto (str) y contengan caracteres no vacíos.


5. Pruebas unitarias en *tests/test_gestion_datos.py*

Se implementaron 8 pruebas unitarias basadas en unittest (5 pruebas base y 3 pruebas adicionales):

1. test_buscar_dispositivo_existente: Verifica la localización correcta de un dispositivo por su id.

2. test_buscar_dispositivo_inexistente: Comprueba que buscar un id inexistente devuelve None.

3. test_validar_dispositivo_correcto: Valida un diccionario completo con campos correctos (True).

4. test_validar_dispositivo_incompleto: Revisa que falte algún campo obligatorio (False).

5. test_cargar_dispositivos: Prueba la carga de un archivo JSON temporal y valida cantidad y contenido.

6. test_validar_dispositivo_nombre_vacio: Rechaza un nombre compuesto únicamente por espacios (False).

7. test_validar_dispositivo_ip_vacia: Rechaza una dirección IP vacía (False).

8. test_validar_dispositivo_tipo_campo_incorrecto: Rechaza un campo obligatorio con tipo de dato distinto a str (False).

  
6. Comandos ejecutados y Resultados obtenidos

python src/prueba_gestion.py
python -m unittest discover -s tests -v 

La prueba rápida en src/prueba_gestion.py cargó los 13 dispositivos desde data/dispositivos.json, recuperó el dispositivo con id: 1 (Router1), validó su estructura (True), devolvió None al consultar el id: 999 y marcó como False un registro incompleto.

La suite de pruebas unitarias con unittest ejecutó las 8 pruebas sin fallos (Ran 8 tests ... OK).  


8. Conceptos fundamentales de API REST
   
API: Interfaz que define cómo distintos componentes o aplicaciones se comunican y solicitan servicios o datos entre sí.

Función en un sistema de software: Permite separar responsabilidades, reutilizar lógica y exponer datos o acciones de manera ordenada a otros módulos o clientes.

REST: Estilo arquitectónico para servicios web centrado en recursos accesibles mediante URLs y operaciones estándar del protocolo HTTP.

Recurso: Elemento o entidad del dominio que se desea administrar y consultar (en este caso, los dispositivos de red).

Endpoint: Ruta o URL específica combinada con un método HTTP donde se atienden las peticiones sobre un recurso.

Protocolo HTTP: Protocolo de comunicación cliente-servidor utilizado para transportar solicitudes y respuestas en la web.

Solicitud vs. respuesta HTTP: La solicitud (request) es el mensaje que envía el cliente con la acción, ruta y posibles datos; la respuesta (response) es lo que devuelve el servidor con un código de estado y, normalmente, un cuerpo de datos.

Métodos HTTP (GET, POST, PUT, DELETE): GET consulta información, POST crea un nuevo recurso, PUT actualiza un recurso existente y DELETE elimina un recurso.

Códigos de estado HTTP: Códigos numéricos devueltos por el servidor para indicar el resultado de la operación (por ejemplo 200, 201, 400 o 404). 

Métodos HTTP aplicados al proyecto

| Método HTTP | Operación | Aplicación | 
| ------ | -------- | ---------- | 
| GET | Consultar | Obtener la lista de dispositivos | 
| POST | Crear | Registrar un dispositivo | 
| PUT | Actualizar | Modificar información de un dispositivo | 
| DELETE | Eliminar | Eliminar un dispositivo | 


9. Diseño de endpoints (/api/dispositivos)

| Método | Endpoint | Qué recibe | Qué operación realiza | Qué respuesta se espera | Código HTTP |
| ------ | -------- | ---------- | --------------------- | ----------------------- | ----------- |
| GET | /api/dispositivos | Nada | Obtiene y devuelve la lista completa de dispositivos registrados | Lista en formato JSON con todos los dispositivos | 200 OK |
| GET | /api/dispositivos/1 | Parámetro `id` en la ruta (ej. `1`) | Busca el dispositivo correspondiente a ese `id` | Objeto JSON del dispositivo o mensaje de error si no existe | 200 OK / 404 Not Found |
| POST | /api/dispositivos | Cuerpo JSON con datos del dispositivo (`nombre`, `tipo`, `ip`, `estado`, etc.) | Valida los campos obligatorios y agrega el nuevo dispositivo al inventario | Objeto JSON del dispositivo creado o detalle de validación | 201 Created / 400 Bad Request |
| PUT | /api/dispositivos/1 | Parámetro `id` en la ruta y cuerpo JSON con campos actualizados | Localiza el dispositivo por `id`, valida los datos y actualiza su información | Objeto JSON del dispositivo actualizado o error si no existe / es inválido | 200 OK / 400 Bad Request / 404 Not Found |
| DELETE | /api/dispositivos/1 | Parámetro `id` en la ruta | Busca el dispositivo por `id` y lo elimina del inventario | Confirmación de eliminación o mensaje de error si no existe | 200 OK / 404 Not Found |

9. Conclusiones

**Laura Valeria de la Luz Hernández** 

Durante esta práctica, la organización de la información fue uno de los aspectos que tuvo mayor importancia, ya que trabajar con los datos de los dispositivos requirió mantener un orden desde el inicio. Al desarrollar las actividades fue necesario prestar atención a la manera en que se almacenaba y distribuía cada dato, considerando que su organización influye en los procesos posteriores. Además, el trabajo con archivos JSON permitió familiarizarse con una forma de manejar información que puede utilizarse en diferentes partes del proyecto. 

**Leonel de la Luz Hernández** 

El trabajo con Python durante esta práctica requirió dedicar tiempo a la escritura y revisión del código, especialmente al momento de comprobar que cada función realizara las operaciones esperadas. Durante el proceso también surgieron situaciones en las que fue necesario revisar los datos y corregir algunos aspectos para evitar errores. Este tipo de actividades requiere paciencia, atención y práctica, ya que resolver los problemas que aparecen durante el desarrollo forma parte del trabajo de programación. 

**Marco Salazar Sánchez** 

Las pruebas realizadas durante esta práctica dieron importancia a la revisión del código y a la manera en que responde ante diferentes situaciones. No basta con que una función realice la operación esperada, también es necesario comprobar qué sucede cuando recibe información incorrecta o incompleta. Por otra parte, la comparación entre los formatos JSON, YAML y XML mostró las distintas formas en que se pueden organizar los datos. Estos ejercicios forman parte de la revisión que debe acompañar el desarrollo de cualquier programa. 

**Mónica Vianey Valle Lucio**

La investigación sobre las API REST permitió relacionar los conceptos de comunicación entre aplicaciones con las necesidades del proyecto integrador. La definición de los recursos y endpoints requirió pensar en las operaciones que se realizarán y en la manera en que se organizará la información. Esta parte de la práctica también dio importancia a la planeación antes de comenzar con la programación, pues establecer una estructura desde el principio ayuda a dar continuidad al trabajo en las siguientes sesiones. 
