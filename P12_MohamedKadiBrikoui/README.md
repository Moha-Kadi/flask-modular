# Práctica 12: Aplicación Flask Modular y Escalable con Docker y NGINX

## 1. Descripción del Proyecto
Esta práctica implementa una aplicación web **Flask** modularizada mediante **Blueprints**. El entorno de despliegue simula una arquitectura de producción utilizando:
- **Gunicorn**: Servidor WSGI para ejecutar la aplicación Python.
- **NGINX**: Servidor web que actúa como proxy inverso.
- **Docker Compose**: Para la orquestación de los contenedores.

## 2. Requisitos
- Docker Engine
- Docker Compose
- Python 3.x (opcional, para ejecutar tests locales)

## 3. Instrucciones de Despliegue
Para construir las imágenes y levantar todo el sistema, ejecuta desde la raíz del proyecto:

```
docker-compose up --build
```

Una vez que los contenedores estén corriendo, podrás acceder a:

- Web Principal: http://localhost:8080/
- Información del Nodo: http://localhost:8080/info
- API REST: http://localhost:8080/api/status

## 4. Endpoints de la API

La API se encuentra bajo el prefijo /api y cuenta con los siguientes endpoints:

- GET /api/status: Devuelve el estado del servicio ({"status": "ok"}).
- GET /api/ping: Endpoint de prueba que responde "pong".
- GET /api/items: Devuelve una lista simulada de elementos.

## 5. Testing
El proyecto incluye scripts y tests automatizados para verificar su funcionamiento.

- A. Script de prueba (Bash)

Este script realiza peticiones curl a la API y muestra las cabeceras HTTP para verificar que NGINX está actuando como proxy (X-Proxied-By):

```
scripts/test_api.sh
```

- B. Tests Unitarios (Pytest)

Para ejecutar los tests de integración, asegúrate de tener instaladas las dependencias (pip install pytest requests) y ejecuta:

```
pytest tests/test_api.py
```