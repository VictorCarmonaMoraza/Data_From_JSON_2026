# 📘 Ejemplo de Consumo de una API Pública con Python

Este proyecto muestra cómo realizar una **solicitud HTTP GET** a una API pública utilizando la librería `requests`, procesar la respuesta en formato **JSON** y acceder a datos específicos en el resultado.

---

## 🚀 Descripción del código

El script realiza los siguientes pasos:

1. **Importa librerías**:
   - `requests` para realizar solicitudes HTTP.
   - `json` para convertir el texto JSON en objetos de Python.

2. **Realiza una solicitud GET** a la API pública [JSONPlaceholder](https://jsonplaceholder.typicode.com/posts), que devuelve una lista de publicaciones en formato JSON.

3. **Convierte la respuesta** en texto (`response.text`) a un objeto Python (lista de diccionarios) usando `json.loads()`.

4. **Accede al contenido del primer post**, extrayendo su campo `body`.

5. **Imprime** el texto del cuerpo del primer post por consola.

---

## 🧩 Código completo

```python
import json
import requests

# Realizar una solicitud GET a una API pública
response = requests.get("https://jsonplaceholder.typicode.com/posts")

# response.text: Devuelve el contenido de la respuesta en formato de texto
# json.loads(): Convierte una cadena JSON en un objeto Python (lista o diccionario)
respuesta = json.loads(response.text)

# Acceder al body del primer post
primer_post = respuesta[0]['body']

print(primer_post)
