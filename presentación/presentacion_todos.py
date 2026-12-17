"""Presentación del recurso todos (implementación del estudiante).

Solicita datos al usuario y presenta los resultados usando prettytable.

El campo completed es booleano: en pantalla se muestra como Sí / No y
al enviarlo a la API se convierte en True / False.
"""

from prettytable import PrettyTable
from negocio import negocio_todos
from auxiliares import menus


def _formatear_completado(valor):
    """Devuelve 'Sí' o 'No' según el valor booleano de completed."""
    return "Sí" if valor in (True, "true", "True") else "No"


def _mostrar_tabla_todos(tareas):
    """Muestra una lista de tareas en una tabla."""
    tabla = PrettyTable()
    tabla.field_names = ["ID", "User ID", "Título", "Completado"]
    for t in tareas:
        tabla.add_row([
            t.get("id"),
            t.get("userId"),
            t.get("title"),
            _formatear_completado(t.get("completed")),
        ])
    print(tabla)


def _mostrar_un_todo(tarea):
    """Muestra una sola tarea."""
    tabla = PrettyTable()
    tabla.field_names = ["Campo", "Valor"]
    tabla.add_row(["ID", tarea.get("id")])
    tabla.add_row(["User ID", tarea.get("userId")])
    tabla.add_row(["Título", tarea.get("title")])
    tabla.add_row(["Completado", _formatear_completado(tarea.get("completed"))])
    print(tabla)


def _solicitar_entero(mensaje, valor_por_defecto):
    """Solicita un número entero; si falla usa el valor por defecto."""
    entrada = input(mensaje).strip()
    try:
        return int(entrada)
    except ValueError:
        print(f"Valor inválido. Se usará {valor_por_defecto}.")
        return valor_por_defecto


def _solicitar_completado():
    """Pregunta si la tarea está completada y devuelve un booleano."""
    entrada = input("¿Completada? (s/n): ").strip().lower()
    return entrada in ("s", "si", "sí", "y", "yes", "true")


def _solicitar_datos_todo():
    """Solicita al usuario los datos para crear o actualizar un todo."""
    print("\nIngresa los datos de la tarea:")
    return {
        "userId": _solicitar_entero("User ID: ", 1),
        "title": input("Título: ").strip() or "Tarea de prueba",
        "completed": _solicitar_completado(),
    }


def _solicitar_id_todo():
    """Solicita y valida un ID de todo dentro del rango disponible."""
    entrada = input(
        f"Ingresa el ID del todo ({negocio_todos.TODO_ID_MIN}-{negocio_todos.TODO_ID_MAX}): "
    ).strip()
    try:
        todo_id = int(entrada)
    except ValueError:
        print(menus.MSG_ERROR_ID)
        return None
    if not (negocio_todos.TODO_ID_MIN <= todo_id <= negocio_todos.TODO_ID_MAX):
        print(
            menus.MSG_ID_FUERA_RANGO.format(
                minimo=negocio_todos.TODO_ID_MIN,
                maximo=negocio_todos.TODO_ID_MAX,
            )
        )
        return None
    return todo_id


def ejecutar():
    """Ejecuta el submenú de todos."""
    while True:
        print("\n--- SUBMENÚ TODOS ---")
        print("1. Consultar todos los todos")
        print("2. Consultar todo por ID")
        print("3. Crear todo")
        print("4. Actualizar todo")
        print("5. Eliminar todo")
        print("6. Volver al menú principal")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            exitoso, datos = negocio_todos.obtener_todos_los_todos()
            if exitoso:
                _mostrar_tabla_todos(datos)
            else:
                print(datos.get("error"))

        elif opcion == "2":
            todo_id = _solicitar_id_todo()
            if todo_id is None:
                continue
            exitoso, datos = negocio_todos.obtener_todo_por_id(todo_id)
            if exitoso:
                _mostrar_un_todo(datos)
            else:
                print(datos.get("error"))

        elif opcion == "3":
            datos = _solicitar_datos_todo()
            exitoso, respuesta = negocio_todos.crear_todo(datos)
            if exitoso:
                print("Tarea creada (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_un_todo(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "4":
            todo_id = _solicitar_id_todo()
            if todo_id is None:
                continue
            datos = _solicitar_datos_todo()
            exitoso, respuesta = negocio_todos.actualizar_todo(todo_id, datos)
            if exitoso:
                print("Tarea actualizada (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_un_todo(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "5":
            todo_id = _solicitar_id_todo()
            if todo_id is None:
                continue
            exitoso, respuesta = negocio_todos.eliminar_todo(todo_id)
            if exitoso:
                print(respuesta.get("mensaje"))
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
            else:
                print(respuesta.get("error"))

        elif opcion == "6":
            print(menus.MSG_VOLVER)
            break
        else:
            print(menus.MSG_ERROR_OPCION)
