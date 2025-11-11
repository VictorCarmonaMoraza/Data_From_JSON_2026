import json
import requests

# Realizar una solicitud GET a una API pública
response = requests.get("https://jsonplaceholder.typicode.com/posts")

#response.text: Devuelve el contenido de la respuesta en formato de texto
#La función json.loads() del módulo json convierte una cadena JSON (texto) en un objeto de Python (normalmente un dict o list).
respuesta = json.loads(response.text)

#Acceder a valores como si fuera un diccionario
#Accedemos el body del primer post
primer_post = respuesta[0]['body']

print(primer_post)
