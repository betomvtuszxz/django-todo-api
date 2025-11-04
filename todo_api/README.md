1.Stateless (Sin Estado)
En nuestra API todo_api, cada solicitud que el cliente (Postman o el navegador) envía al servidor es completamente independiente de las solicitudes anteriores.

Significado: El servidor no guarda información de sesión ni el "estado" de un usuario entre peticiones.

Ejemplo Práctico: Cuando envías un POST para crear una tarea, y luego envías un GET para listar todas las tareas, el servidor procesa estas dos peticiones como si fueran la primera vez. No asume que el GET está relacionado con el POST anterior.

Ventaja: Esto mejora la escalabilidad. Si necesitas manejar más tráfico, puedes añadir más servidores, y cualquiera de ellos puede manejar cualquier solicitud sin preocuparse por la información de sesión.

2.JSON como Formato de Intercambio
El formato JSON (JavaScript Object Notation) es el estándar para el intercambio de datos en esta API.

Uso: Utilizamos JSON para enviar datos al servidor (en peticiones POST y PATCH) y para recibir datos del servidor (en respuestas GET).

Evidencia: Esto se confirma al establecer el encabezado Content-Type: application/json en las solicitudes salientes, y recibiendo respuestas formateadas en JSON.

Ventaja: JSON es ligero, legible tanto por humanos como por máquinas, y es el lenguaje nativo para las aplicaciones web modernas (JavaScript).

3.Versionado en la Ruta (/api/v1/)
La API utiliza un sistema de versionado claro incluido directamente en la URL del endpoint.

Ruta Base: Todos los endpoints comienzan con /api/v1/.

Ejemplo: En lugar de mitarea.com/tareas/, la ruta es mitarea.com/api/v1/tareas/.

Cliente (curl/SPA)	Representa al consumidor de la API (un navegador, Postman, o una aplicación web). Se encarga de iniciar la solicitud HTTP.
API /api/v1 (DRF ViewSets/URLs)	Es la capa de entrada de la API. Se encarga de enrutar la petición (/api/v1/tareas/) al código correcto (ViewSets) y de manejar el verbo HTTP (GET, POST, etc.).
Lógica/Serializers (Validación)	El Serializer actúa como traductor entre el JSON y el Modelo Django. Su función principal es validar que los datos entrantes (como el campo titulo de una tarea) cumplan con las reglas de negocio, y prepararlos para guardarlos.
Modelo Django (ORM)	Es la capa de abstracción de datos (Object-Relational Mapping). Define la estructura de la tabla (id, titulo, hecho) y permite interactuar con la base de datos usando código Python en lugar de SQL.
DB SQLite (local)	Es la base de datos física donde se persisten todos los datos de las tareas creadas por la aplicación. En este caso, usamos SQLite de forma local para simplicidad.