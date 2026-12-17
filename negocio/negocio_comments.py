"""Capa de negocio para el recurso comments (implementación del estudiante).

Envía solicitudes HTTP a JSONPlaceholder y valida que las respuestas
estén en el rango 2xx (exitosas).

El recurso comments usa los campos: postId, name, email y body.
"""

import requests
from auxiliares.urls import obtener_url

# JSONPlaceholder tiene comentarios con id del 1 al 500.
COMMENT_ID_MIN = 1
COMMENT_ID_MAX = 500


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


def obtener_todos_los_comentarios():
    """Consulta y devuelve la lista de todos los comentarios."""
    url = obtener_url("comments")
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar comentarios."}


def obtener_comment_por_id(comment_id):
    """Consulta y devuelve un comentario por su ID."""
    url = f"{obtener_url('comments')}/{comment_id}"
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar el comment {comment_id}."}


def crear_comment(datos):
    """Crea un nuevo comentario (POST)."""
    url = obtener_url("comments")
    ok, respuesta = _realizar_peticion(requests.post, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al crear el comentario."}


def actualizar_comment(comment_id, datos):
    """Actualiza un comentario existente (PUT)."""
    url = f"{obtener_url('comments')}/{comment_id}"
    ok, respuesta = _realizar_peticion(requests.put, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al actualizar el comment {comment_id}."}


def eliminar_comment(comment_id):
    """Elimina un comentario (DELETE)."""
    url = f"{obtener_url('comments')}/{comment_id}"
    ok, respuesta = _realizar_peticion(requests.delete, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, {"mensaje": f"Comment {comment_id} eliminado (respuesta de ejemplo)."}
    return False, {"error": f"Error {respuesta.status_code} al eliminar el comment {comment_id}."}
