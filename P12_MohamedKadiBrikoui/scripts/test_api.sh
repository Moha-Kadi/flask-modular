echo "* Iniciando pruebas de la API *"

echo "1. Probando /api/status..."
curl -i http://localhost:8080/api/status
echo -e "\n"

echo "2. Probando /api/ping..."
curl -i http://localhost:8080/api/ping
echo -e "\n"

echo "3. Probando /api/items..."
curl -i http://localhost:8080/api/items
echo -e "\n"

echo "* Pruebas finalizadas *"