import requests
from auxiliares.urls import users_url

respuesta = requests.get(users_url, timeout=10)

print(f"\n{respuesta.status_code}")
print(f"\n{respuesta.headers}")
print(f"\n{respuesta.content}")
print(f"\n{respuesta.json}")
