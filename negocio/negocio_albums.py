"""Capa de negocio para el recurso albums (implementación del estudiante).

Envía solicitudes HTTP a JSONPlaceholder y valida que las respuestas
estén en el rango 2xx (exitosas).

El recurso albums usa los campos: userId y title.
"""

import requests
from auxiliares.urls import obtener_url

# JSONPlaceholder tiene álbumes con id del 1 al 100.
ALBUM_ID_MIN = 1
ALBUM_ID_MAX = 100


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


def obtener_todos_los_albums():
    """Consulta y devuelve la lista de todos los álbumes."""
    url = obtener_url("albums")
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar albums."}


def obtener_album_por_id(album_id):
    """Consulta y devuelve un álbum por su ID."""
    url = f"{obtener_url('albums')}/{album_id}"
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar el album {album_id}."}


def crear_album(datos):
    """Crea un nuevo álbum (POST)."""
    url = obtener_url("albums")
    ok, respuesta = _realizar_peticion(requests.post, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al crear el album."}


def actualizar_album(album_id, datos):
    """Actualiza un álbum existente (PUT)."""
    url = f"{obtener_url('albums')}/{album_id}"
    ok, respuesta = _realizar_peticion(requests.put, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al actualizar el album {album_id}."}


def eliminar_album(album_id):
    """Elimina un álbum (DELETE)."""
    url = f"{obtener_url('albums')}/{album_id}"
    ok, respuesta = _realizar_peticion(requests.delete, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, {"mensaje": f"Album {album_id} eliminado (respuesta de ejemplo)."}
    return False, {"error": f"Error {respuesta.status_code} al eliminar el album {album_id}."}
