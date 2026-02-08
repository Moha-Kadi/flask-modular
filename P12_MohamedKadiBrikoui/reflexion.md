# Reflexión Personal

### ¿Qué has aprendido en esta práctica?
He aprendido a organizar mejor el código usando **Blueprints** para no tenerlo todo mezclado en un solo archivo. También he entendido cómo conectar las piezas (Flask, Gunicorn y NGINX) usando **Docker Compose** para que funcionen juntas como en una empresa real.

### ¿Qué problemas encontraste?
1. **El comando de Docker:** Al principio no me iba el `docker compose` y me daba error de "command not found".
2. **Lío con los puertos:** Los tests me fallaban porque intentaba conectar al puerto 8080 desde dentro del contenedor, pero ahí solo existe el 8000.
3. **Instalar librerías:** No me dejaba usar `pip install` para bajar pytest por un bloqueo de seguridad de Ubuntu.

### ¿Cómo los resolviste?
1. Me di cuenta de que mi versión necesitaba el guion: `docker-compose`.
2. Cambié la forma de lanzar los tests para hacerlo desde fuera (mi PC) apuntando al puerto correcto de NGINX.
3. Usé `sudo apt install python3-pytest` para instalarlo desde el sistema en vez de forzar el pip.