
# Respuestas Técnicas de Comprobación

### 1. ¿Qué puerto usa Gunicorn?
Gunicorn usa el puerto **8000**. Es un puerto interno del contenedor; nosotros no entramos ahí directamente, sino que NGINX le envía los datos a ese puerto.

### 2. ¿Qué hace el archivo nginx_app.conf?
Configura NGINX como **proxy inverso**. Básicamente hace dos cosas: recibe las peticiones en el puerto 80 y se las pasa al contenedor `web` (Gunicorn) en el puerto 8000. También añade una cabecera llamada `X-Proxied-By` para dejar rastro de que pasó por ahí.

### 3. ¿Dónde se escriben los logs?
Se guardan en el archivo `logs/app.log`. Gracias al volumen que configuramos en Docker, lo que pasa dentro del contenedor se escribe directamente en la carpeta de mi ordenador para poder verlo fácil.

### 4. ¿Para qué sirve wsgi.py?
Es el archivo de arranque. Gunicorn lo usa para importar la aplicación (la función `create_app`) y ponerla en marcha en el servidor.
