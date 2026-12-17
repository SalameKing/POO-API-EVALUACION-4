"""Capa de negocio para el recurso posts (ejemplo de referencia ya implementado).

Envía solicitudes HTTP a JSONPlaceholder y valida que las respuestas
estén en el rango 2xx (exitosas).

Este archivo sirve de ejemplo para entender cómo se implementa cada recurso.
Los demás recursos siguen exactamente el mismo patrón.
"""

import requests
from auxiliares.urls import obtener_url

# JSONPlaceholder tiene publicaciones con id del 1 al 100.
POST_ID_MIN = 1
POST_ID_MAX = 100


def _es_exitoso(respuesta):
    """Devuelve True si el código de estado HTTP está en el rango 2xx.

    Una respuesta se considera exitosa cuando su código está entre 200 y 299.
    """
    return 200 <= respuesta.status_code < 300


def _realizar_peticion(metodo, url, datos=None):
    """Ejecuta una petición HTTP y controla los fallos de conexión.

    Devuelve (True, respuesta) cuando la solicitud se realizó, o
    (False, {'error': ...}) cuando no fue posible contactar a la API.
    """
    try:
        respuesta = metodo(url, json=datos, timeout=10)
    except requests.exceptions.ConnectionError:
        return False, {"error": "No se pudo conectar con la API. Revisa tu conexión a internet."}
    except requests.exceptions.Timeout:
        return False, {"error": "La API tardó demasiado en responder. Vuelve a intentarlo."}
    except requests.exceptions.RequestException:
        return False, {"error": "Ocurrió un error inesperado al realizar la solicitud."}
    return True, respuesta


def obtener_todos_los_posts():
    """Consulta y devuelve la lista de todas las publicaciones."""
    url = obtener_url("posts")
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar publicaciones."}


def obtener_post_por_id(post_id):
    """Consulta y devuelve una publicación por su ID."""
    url = f"{obtener_url('posts')}/{post_id}"
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar el post {post_id}."}


def crear_post(datos):
    """Crea una nueva publicación (POST)."""
    url = obtener_url("posts")
    ok, respuesta = _realizar_peticion(requests.post, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al crear la publicación."}


def actualizar_post(post_id, datos):
    """Actualiza una publicación existente (PUT)."""
    url = f"{obtener_url('posts')}/{post_id}"
    ok, respuesta = _realizar_peticion(requests.put, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al actualizar el post {post_id}."}


def eliminar_post(post_id):
    """Elimina una publicación (DELETE)."""
    url = f"{obtener_url('posts')}/{post_id}"
    ok, respuesta = _realizar_peticion(requests.delete, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, {"mensaje": f"Post {post_id} eliminado (respuesta de ejemplo)."}
    return False, {"error": f"Error {respuesta.status_code} al eliminar el post {post_id}."}
