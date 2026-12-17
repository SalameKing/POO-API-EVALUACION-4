"""Presentación del recurso photos (implementación del estudiante).

Solicita datos al usuario y presenta los resultados usando prettytable.
"""

from prettytable import PrettyTable
from negocio import negocio_photos
from auxiliares import menus


def _mostrar_tabla_photos(fotos):
    """Muestra una lista de fotos en una tabla."""
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Album ID", "Título", "URL", "Thumbnail"]
    for p in fotos:
        tabla.add_row([
            p.get("id"),
            p.get("albumId"),
            p.get("title"),
            p.get("url"),
            p.get("thumbnailUrl"),
        ])
    print(tabla)


def _mostrar_una_photo(foto):
    """Muestra una sola foto."""
    tabla = PrettyTable()
    tabla.field_names = ["Campo", "Valor"]
    tabla.add_row(["ID", foto.get("id")])
    tabla.add_row(["Album ID", foto.get("albumId")])
    tabla.add_row(["Título", foto.get("title")])
    tabla.add_row(["URL", foto.get("url")])
    tabla.add_row(["Thumbnail", foto.get("thumbnailUrl")])
    print(tabla)


def _solicitar_entero(mensaje, valor_por_defecto):
    """Solicita un número entero; si falla usa el valor por defecto."""
    entrada = input(mensaje).strip()
    try:
        return int(entrada)
    except ValueError:
        print(f"Valor inválido. Se usará {valor_por_defecto}.")
        return valor_por_defecto


def _solicitar_datos_photo():
    """Solicita al usuario los datos para crear o actualizar una photo."""
    print("\nIngresa los datos de la foto:")
    return {
        "albumId": _solicitar_entero("Album ID: ", 1),
        "title": input("Título: ").strip() or "Foto de prueba",
        "url": input("URL: ").strip() or "https://via.placeholder.com/600",
        "thumbnailUrl": input("Thumbnail URL: ").strip() or "https://via.placeholder.com/150",
    }


def _solicitar_id_photo():
    """Solicita y valida un ID de photo dentro del rango disponible."""
    entrada = input(
        f"Ingresa el ID de la photo ({negocio_photos.PHOTO_ID_MIN}-{negocio_photos.PHOTO_ID_MAX}): "
    ).strip()
    try:
        photo_id = int(entrada)
    except ValueError:
        print(menus.MSG_ERROR_ID)
        return None
    if not (negocio_photos.PHOTO_ID_MIN <= photo_id <= negocio_photos.PHOTO_ID_MAX):
        print(
            menus.MSG_ID_FUERA_RANGO.format(
                minimo=negocio_photos.PHOTO_ID_MIN,
                maximo=negocio_photos.PHOTO_ID_MAX,
            )
        )
        return None
    return photo_id


def ejecutar():
    """Ejecuta el submenú de photos."""
    while True:
        print("\n--- SUBMENÚ PHOTOS ---")
        print("1. Consultar todas las photos")
        print("2. Consultar photo por ID")
        print("3. Crear photo")
        print("4. Actualizar photo")
        print("5. Eliminar photo")
        print("6. Volver al menú principal")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            exitoso, datos = negocio_photos.obtener_todas_las_photos()
            if exitoso:
                _mostrar_tabla_photos(datos)
            else:
                print(datos.get("error"))

        elif opcion == "2":
            photo_id = _solicitar_id_photo()
            if photo_id is None:
                continue
            exitoso, datos = negocio_photos.obtener_photo_por_id(photo_id)
            if exitoso:
                _mostrar_una_photo(datos)
            else:
                print(datos.get("error"))

        elif opcion == "3":
            datos = _solicitar_datos_photo()
            exitoso, respuesta = negocio_photos.crear_photo(datos)
            if exitoso:
                print("Foto creada (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_una_photo(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "4":
            photo_id = _solicitar_id_photo()
            if photo_id is None:
                continue
            datos = _solicitar_datos_photo()
            exitoso, respuesta = negocio_photos.actualizar_photo(photo_id, datos)
            if exitoso:
                print("Foto actualizada (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_una_photo(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "5":
            photo_id = _solicitar_id_photo()
            if photo_id is None:
                continue
            exitoso, respuesta = negocio_photos.eliminar_photo(photo_id)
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
