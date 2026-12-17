"""Definición de las URLs de los recursos de la API JSONPlaceholder.

Este archivo concentra todas las direcciones web (endpoints) que usa la
aplicación para hablar con la API pública de prueba JSONPlaceholder.
Así, si alguna URL cambia, solo hay que editarla aquí y no en todos los
archivos del programa.
"""

# Dirección base de la API pública de prueba JSONPlaceholder.
BASE_URL = "https://jsonplaceholder.typicode.com"

# Diccionario que asocia el nombre de cada recurso con su URL completa.
# Cada clave (ej. "users") se usa en el menú y en los archivos de negocio.
URLS = {
    "posts": f"{BASE_URL}/posts",
    "comments": f"{BASE_URL}/comments",
    "albums": f"{BASE_URL}/albums",
    "photos": f"{BASE_URL}/photos",
    "todos": f"{BASE_URL}/todos",
    "users": f"{BASE_URL}/users",
}


def obtener_url(recurso):
    """Devuelve la URL completa de un recurso dada su clave.

    Ejemplo:
        >>> obtener_url("users")
        'https://jsonplaceholder.typicode.com/users'

    Si el recurso no existe, devuelve None.
    """
    return URLS.get(recurso)
