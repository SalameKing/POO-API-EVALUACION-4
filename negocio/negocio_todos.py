"""Capa de negocio para el recurso todos (implementación del estudiante).

Envía solicitudes HTTP a JSONPlaceholder y valida que las respuestas
estén en el rango 2xx (exitosas).

El recurso todos usa los campos: userId, title y completed.
completed es un valor booleano (True / False).
"""

import requests
from auxiliares.urls import obtener_url

# JSONPlaceholder tiene tareas con id del 1 al 200.
TODO_ID_MIN = 1
TODO_ID_MAX = 200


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


def obtener_todos_los_todos():
    """Consulta y devuelve la lista de todas las tareas."""
    url = obtener_url("todos")
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar todos."}


def obtener_todo_por_id(todo_id):
    """Consulta y devuelve una tarea por su ID."""
    url = f"{obtener_url('todos')}/{todo_id}"
    ok, respuesta = _realizar_peticion(requests.get, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al consultar el todo {todo_id}."}


def crear_todo(datos):
    """Crea una nueva tarea (POST)."""
    url = obtener_url("todos")
    ok, respuesta = _realizar_peticion(requests.post, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al crear el todo."}


def actualizar_todo(todo_id, datos):
    """Actualiza una tarea existente (PUT)."""
    url = f"{obtener_url('todos')}/{todo_id}"
    ok, respuesta = _realizar_peticion(requests.put, url, datos)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, respuesta.json()
    return False, {"error": f"Error {respuesta.status_code} al actualizar el todo {todo_id}."}


def eliminar_todo(todo_id):
    """Elimina una tarea (DELETE)."""
    url = f"{obtener_url('todos')}/{todo_id}"
    ok, respuesta = _realizar_peticion(requests.delete, url)
    if not ok:
        return False, respuesta
    if _es_exitoso(respuesta):
        return True, {"mensaje": f"Todo {todo_id} eliminado (respuesta de ejemplo)."}
    return False, {"error": f"Error {respuesta.status_code} al eliminar el todo {todo_id}."}
