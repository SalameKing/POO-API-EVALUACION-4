"""Presentación del recurso comments (implementación del estudiante).

Solicita datos al usuario y presenta los resultados usando prettytable.
"""

from prettytable import PrettyTable
from negocio import negocio_comments
from auxiliares import menus


def _mostrar_tabla_comentarios(comentarios):
    """Muestra una lista de comentarios en una tabla."""
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Post ID", "Nombre", "Email", "Cuerpo"]
    for c in comentarios:
        tabla.add_row([
            c.get("id"),
            c.get("postId"),
            c.get("name"),
            c.get("email"),
            c.get("body"),
        ])
    print(tabla)


def _mostrar_un_comentario(comentario):
    """Muestra un solo comentario."""
    tabla = PrettyTable()
    tabla.field_names = ["Campo", "Valor"]
    tabla.add_row(["ID", comentario.get("id")])
    tabla.add_row(["Post ID", comentario.get("postId")])
    tabla.add_row(["Nombre", comentario.get("name")])
    tabla.add_row(["Email", comentario.get("email")])
    tabla.add_row(["Cuerpo", comentario.get("body")])
    print(tabla)


def _solicitar_entero(mensaje, valor_por_defecto):
    """Solicita un número entero; si falla usa el valor por defecto."""
    entrada = input(mensaje).strip()
    try:
        return int(entrada)
    except ValueError:
        print(f"Valor inválido. Se usará {valor_por_defecto}.")
        return valor_por_defecto


def _solicitar_email():
    """Solicita un email y valida que tenga formato básico."""
    for _ in range(3):
        email = input("Email: ").strip()
        if email == "":
            return "ejemplo@correo.com"
        if "@" in email and "." in email.split("@")[-1]:
            return email
        print("El email debe tener un formato válido (ej: nombre@dominio.com).")
    print("Se usará el email por defecto.")
    return "ejemplo@correo.com"


def _solicitar_datos_comment():
    """Solicita al usuario los datos para crear o actualizar un comment."""
    print("\nIngresa los datos del comentario:")
    return {
        "postId": _solicitar_entero("Post ID: ", 1),
        "name": input("Nombre: ").strip() or "Comentario de prueba",
        "email": _solicitar_email(),
        "body": input("Cuerpo: ").strip() or "Cuerpo del comentario de prueba",
    }


def _solicitar_id_comment():
    """Solicita y valida un ID de comment dentro del rango disponible."""
    entrada = input(
        f"Ingresa el ID del comment ({negocio_comments.COMMENT_ID_MIN}-{negocio_comments.COMMENT_ID_MAX}): "
    ).strip()
    try:
        comment_id = int(entrada)
    except ValueError:
        print(menus.MSG_ERROR_ID)
        return None
    if not (negocio_comments.COMMENT_ID_MIN <= comment_id <= negocio_comments.COMMENT_ID_MAX):
        print(
            menus.MSG_ID_FUERA_RANGO.format(
                minimo=negocio_comments.COMMENT_ID_MIN,
                maximo=negocio_comments.COMMENT_ID_MAX,
            )
        )
        return None
    return comment_id


def ejecutar():
    """Ejecuta el submenú de comments."""
    while True:
        print("\n--- SUBMENÚ COMMENTS ---")
        print("1. Consultar todos los comments")
        print("2. Consultar comment por ID")
        print("3. Crear comment")
        print("4. Actualizar comment")
        print("5. Eliminar comment")
        print("6. Volver al menú principal")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            exitoso, datos = negocio_comments.obtener_todos_los_comentarios()
            if exitoso:
                _mostrar_tabla_comentarios(datos)
            else:
                print(datos.get("error"))

        elif opcion == "2":
            comment_id = _solicitar_id_comment()
            if comment_id is None:
                continue
            exitoso, datos = negocio_comments.obtener_comment_por_id(comment_id)
            if exitoso:
                _mostrar_un_comentario(datos)
            else:
                print(datos.get("error"))

        elif opcion == "3":
            datos = _solicitar_datos_comment()
            exitoso, respuesta = negocio_comments.crear_comment(datos)
            if exitoso:
                print("Comentario creado (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_un_comentario(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "4":
            comment_id = _solicitar_id_comment()
            if comment_id is None:
                continue
            datos = _solicitar_datos_comment()
            exitoso, respuesta = negocio_comments.actualizar_comment(comment_id, datos)
            if exitoso:
                print("Comentario actualizado (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_un_comentario(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "5":
            comment_id = _solicitar_id_comment()
            if comment_id is None:
                continue
            exitoso, respuesta = negocio_comments.eliminar_comment(comment_id)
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
