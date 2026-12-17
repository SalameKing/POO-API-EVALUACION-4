"""Presentación del recurso albums (implementación del estudiante).

Solicita datos al usuario y presenta los resultados usando prettytable.
"""

from prettytable import PrettyTable
from negocio import negocio_albums
from auxiliares import menus


def _mostrar_tabla_albums(albums):
    """Muestra una lista de álbumes en una tabla."""
    tabla = PrettyTable()
    tabla.field_names = ["ID", "User ID", "Título"]
    for a in albums:
        tabla.add_row([a.get("id"), a.get("userId"), a.get("title")])
    print(tabla)


def _mostrar_un_album(album):
    """Muestra un solo álbum."""
    tabla = PrettyTable()
    tabla.field_names = ["Campo", "Valor"]
    tabla.add_row(["ID", album.get("id")])
    tabla.add_row(["User ID", album.get("userId")])
    tabla.add_row(["Título", album.get("title")])
    print(tabla)


def _solicitar_entero(mensaje, valor_por_defecto):
    """Solicita un número entero; si falla usa el valor por defecto."""
    entrada = input(mensaje).strip()
    try:
        return int(entrada)
    except ValueError:
        print(f"Valor inválido. Se usará {valor_por_defecto}.")
        return valor_por_defecto


def _solicitar_datos_album():
    """Solicita al usuario los datos para crear o actualizar un album."""
    print("\nIngresa los datos del álbum:")
    return {
        "userId": _solicitar_entero("User ID: ", 1),
        "title": input("Título: ").strip() or "Álbum de prueba",
    }


def _solicitar_id_album():
    """Solicita y valida un ID de album dentro del rango disponible."""
    entrada = input(
        f"Ingresa el ID del album ({negocio_albums.ALBUM_ID_MIN}-{negocio_albums.ALBUM_ID_MAX}): "
    ).strip()
    try:
        album_id = int(entrada)
    except ValueError:
        print(menus.MSG_ERROR_ID)
        return None
    if not (negocio_albums.ALBUM_ID_MIN <= album_id <= negocio_albums.ALBUM_ID_MAX):
        print(
            menus.MSG_ID_FUERA_RANGO.format(
                minimo=negocio_albums.ALBUM_ID_MIN,
                maximo=negocio_albums.ALBUM_ID_MAX,
            )
        )
        return None
    return album_id


def ejecutar():
    """Ejecuta el submenú de albums."""
    while True:
        print("\n--- SUBMENÚ ALBUMS ---")
        print("1. Consultar todos los albums")
        print("2. Consultar album por ID")
        print("3. Crear album")
        print("4. Actualizar album")
        print("5. Eliminar album")
        print("6. Volver al menú principal")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            exitoso, datos = negocio_albums.obtener_todos_los_albums()
            if exitoso:
                _mostrar_tabla_albums(datos)
            else:
                print(datos.get("error"))

        elif opcion == "2":
            album_id = _solicitar_id_album()
            if album_id is None:
                continue
            exitoso, datos = negocio_albums.obtener_album_por_id(album_id)
            if exitoso:
                _mostrar_un_album(datos)
            else:
                print(datos.get("error"))

        elif opcion == "3":
            datos = _solicitar_datos_album()
            exitoso, respuesta = negocio_albums.crear_album(datos)
            if exitoso:
                print("Álbum creado (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_un_album(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "4":
            album_id = _solicitar_id_album()
            if album_id is None:
                continue
            datos = _solicitar_datos_album()
            exitoso, respuesta = negocio_albums.actualizar_album(album_id, datos)
            if exitoso:
                print("Álbum actualizado (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_un_album(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "5":
            album_id = _solicitar_id_album()
            if album_id is None:
                continue
            exitoso, respuesta = negocio_albums.eliminar_album(album_id)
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
