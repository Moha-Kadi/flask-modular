# Usamos una imagen ligera de Python
FROM python:3.9-slim

# Directorio de trabajo en el contenedor
WORKDIR /app

# Copiamos los requisitos e instalamos dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el resto del código de la aplicación
COPY . .

# Exponemos el puerto 8000 (donde escucha Gunicorn)
EXPOSE 8000

# Comando para arrancar Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "wsgi:app"]