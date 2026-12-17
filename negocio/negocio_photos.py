"""Capa de negocio para el recurso photos (implementación del estudiante).

Envía solicitudes HTTP a JSONPlaceholder y valida que las respuestas
estén en el rango 2xx (exitosas).

El recurso photos usa los campos: albumId, title, url y thumbnailUrl.
"""

import requests
from auxiliares.urls import obtener_url

# JSONPlaceholder tiene fotos con id del 1 al 5000.
PHOTO_ID_MIN = 1
PHOTO_ID_MAX = 5000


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


def obtener_todas_las_photos():
    """Consulta y devuelve la lista de todas las fotos."""
    url = obtener_url("photos")
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar photos."}


def obtener_photo_por_id(photo_id):
    """Consulta y devuelve una foto por su ID."""
    url = f"{obtener_url('photos')}/{photo_id}"
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar la photo {photo_id}."}


def crear_photo(datos):
    """Crea una nueva foto (POST)."""
    url = obtener_url("photos")
    ok, respuesta = _realizar_peticion(requests.post, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al crear la photo."}


def actualizar_photo(photo_id, datos):
    """Actualiza una foto existente (PUT)."""
    url = f"{obtener_url('photos')}/{photo_id}"
    ok, respuesta = _realizar_peticion(requests.put, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al actualizar la photo {photo_id}."}


def eliminar_photo(photo_id):
    """Elimina una foto (DELETE)."""
    url = f"{obtener_url('photos')}/{photo_id}"
    ok, respuesta = _realizar_peticion(requests.delete, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, {"mensaje": f"Photo {photo_id} eliminada (respuesta de ejemplo)."}
    return False, {"error": f"Error {respuesta.status_code} al eliminar la photo {photo_id}."}
