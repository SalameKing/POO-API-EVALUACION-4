"""Capa de negocio para el recurso usuarios (implementación del estudiante).

Envía solicitudes HTTP a JSONPlaceholder y valida que las respuestas
estén en el rango 2xx (exitosas).

El recurso users incluye campos anidados:
- address: objeto con street, suite, city, zipcode y geo (lat, lng)
- company: objeto con name, catchPhrase y bs
"""

import requests
from auxiliares.urls import obtener_url

# JSONPlaceholder tiene usuarios con id del 1 al 10.
USUARIO_ID_MIN = 1
USUARIO_ID_MAX = 10


def _es_exitoso(respuesta):
    """Devuelve True si el código de estado HTTP está en el rango 2xx."""
    return 200 <= respuesta.status_code < 300


def _realizar_peticion(metodo, url, datos=None):
    """Ejecuta una petición HTTP y controla los fallos de conexión."""
    try:
        respuesta = metodo(url, json=datos, timeout=10)
    except requests.exceptions.ConnectionError:
        return False, {"error": "No se pudo conectar con la API. Revisa tu conexión a internet."}
    except requests.exceptions.Timeout:
        return False, {"error": "La API tardó demasiado en responder. Vuelve a intentarlo."}
    except requests.exceptions.RequestException:
        return False, {"error": "Ocurrió un error inesperado al realizar la solicitud."}
    return True, respuesta


def obtener_todos_los_usuarios():
    """Consulta y devuelve la lista de todos los usuarios."""
    url = obtener_url("users")
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar usuarios."}


def obtener_usuario_por_id(usuario_id):
    """Consulta y devuelve un usuario por su ID."""
    url = f"{obtener_url('users')}/{usuario_id}"
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar el usuario {usuario_id}."}


def crear_usuario(datos):
    """Crea un nuevo usuario (POST)."""
    url = obtener_url("users")
    ok, respuesta = _realizar_peticion(requests.post, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al crear el usuario."}


def actualizar_usuario(usuario_id, datos):
    """Actualiza un usuario existente (PUT)."""
    url = f"{obtener_url('users')}/{usuario_id}"
    ok, respuesta = _realizar_peticion(requests.put, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al actualizar el usuario {usuario_id}."}


def eliminar_usuario(usuario_id):
    """Elimina un usuario (DELETE)."""
    url = f"{obtener_url('users')}/{usuario_id}"
    ok, respuesta = _realizar_peticion(requests.delete, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, {"mensaje": f"Usuario {usuario_id} eliminado (respuesta de ejemplo)."}
    return False, {"error": f"Error {respuesta.status_code} al eliminar el usuario {usuario_id}."}
