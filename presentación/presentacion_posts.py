"""Presentación del recurso posts (ejemplo de referencia ya implementado).

Solicita datos al usuario y presenta los resultados usando prettytable.
"""

from prettytable import PrettyTable
from negocio import negocio_posts


def _mostrar_tabla_post(posts):
    """Muestra una lista de publicaciones en una tabla."""
    tabla = PrettyTable()
    tabla.field_names = ["ID", "User ID", "Título", "Cuerpo"]
    for post in posts:
        tabla.add_row([post.get("id"), post.get("userId"), post.get("title"), post.get("body")])
    print(tabla)


def _mostrar_un_post(post):
    """Muestra una sola publicación."""
    tabla = PrettyTable()
    tabla.field_names = ["Campo", "Valor"]
    tabla.add_row(["ID", post.get("id")])
    tabla.add_row(["User ID", post.get("userId")])
    tabla.add_row(["Título", post.get("title")])
    tabla.add_row(["Cuerpo", post.get("body")])
    print(tabla)


def _solicitar_datos_post():
    """Solicita al usuario los datos para crear o actualizar un post."""
    try:
        user_id = int(input("User ID: ").strip())
    except ValueError:
        print("User ID inválido. Se usará 1.")
        user_id = 1
    title = input("Título: ").strip()
    body = input("Cuerpo: ").strip()
    return {"userId": user_id, "title": title, "body": body}


def _solicitar_id_post():
    """Solicita y valida un ID de post entre 1 y 100."""
    entrada = input(f"Ingresa el ID del post ({negocio_posts.POST_ID_MIN}-{negocio_posts.POST_ID_MAX}): ").strip()
    try:
        post_id = int(entrada)
    except ValueError:
        print("ID inválido.")
        return None
    if not (negocio_posts.POST_ID_MIN <= post_id <= negocio_posts.POST_ID_MAX):
        print("El ID debe estar entre 1 y 100.")
        return None
    return post_id


def ejecutar():
    """Ejecuta el submenú de posts."""
    while True:
        print("\n--- SUBMENÚ POSTS ---")
        print("1. Consultar todas las publicaciones")
        print("2. Consultar una publicación por ID")
        print("3. Crear una publicación de prueba")
        print("4. Actualizar una publicación de prueba")
        print("5. Eliminar una publicación de prueba")
        print("6. Volver al menú principal")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            exitoso, datos = negocio_posts.obtener_todos_los_posts()
            if exitoso:
                _mostrar_tabla_post(datos)
            else:
                print(datos.get("error"))

        elif opcion == "2":
            post_id = _solicitar_id_post()
            if post_id is None:
                continue
            exitoso, datos = negocio_posts.obtener_post_por_id(post_id)
            if exitoso:
                _mostrar_un_post(datos)
            else:
                print(datos.get("error"))

        elif opcion == "3":
            datos = _solicitar_datos_post()
            exitoso, respuesta = negocio_posts.crear_post(datos)
            if exitoso:
                print("Publicación creada (respuesta de ejemplo):")
                _mostrar_un_post(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "4":
            post_id = _solicitar_id_post()
            if post_id is None:
                continue
            datos = _solicitar_datos_post()
            exitoso, respuesta = negocio_posts.actualizar_post(post_id, datos)
            if exitoso:
                print("Publicación actualizada (respuesta de ejemplo):")
                _mostrar_un_post(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "5":
            post_id = _solicitar_id_post()
            if post_id is None:
                continue
            exitoso, respuesta = negocio_posts.eliminar_post(post_id)
            if exitoso:
                print(respuesta.get("mensaje"))
            else:
                print(respuesta.get("error"))

        elif opcion == "6":
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
