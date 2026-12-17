"""Presentación del recurso usuarios (implementación del estudiante).

Solicita datos al usuario y presenta los resultados usando prettytable.
Incluye el manejo de los campos anidados address y company.
"""

from prettytable import PrettyTable
from negocio import negocio_usuarios


def _formatear_direccion(usuario):
    """Devuelve una cadena legible con la dirección anidada de un usuario."""
    direccion = usuario.get("address", {}) or {}
    geo = direccion.get("geo", {}) or {}
    return (
        f"{direccion.get('street', '')}, {direccion.get('suite', '')}, "
        f"{direccion.get('city', '')} - {direccion.get('zipcode', '')} "
        f"(geo: {geo.get('lat', '')}, {geo.get('lng', '')})"
    )


def _formatear_compañía(usuario):
    """Devuelve una cadena legible con la compañía anidada de un usuario."""
    compañía = usuario.get("company", {}) or {}
    return f"{compañía.get('name', '')} | {compañía.get('catchPhrase', '')} | {compañía.get('bs', '')}"


def _mostrar_tabla_usuarios(usuarios):
    """Muestra una lista de usuarios en una tabla."""
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Nombre", "Usuario", "Email", "Teléfono", "Web"]
    for u in usuarios:
        tabla.add_row([
            u.get("id"),
            u.get("name"),
            u.get("username"),
            u.get("email"),
            u.get("phone"),
            u.get("website"),
        ])
    print(tabla)


def _mostrar_un_usuario(usuario):
    """Muestra el detalle completo de un usuario, incluidos campos anidados."""
    tabla = PrettyTable()
    tabla.field_names = ["Campo", "Valor"]
    tabla.add_row(["ID", usuario.get("id")])
    tabla.add_row(["Nombre", usuario.get("name")])
    tabla.add_row(["Usuario", usuario.get("username")])
    tabla.add_row(["Email", usuario.get("email")])
    tabla.add_row(["Teléfono", usuario.get("phone")])
    tabla.add_row(["Web", usuario.get("website")])
    tabla.add_row(["Dirección", _formatear_direccion(usuario)])
    tabla.add_row(["Compañía", _formatear_compañía(usuario)])
    print(tabla)


def _solicitar_entero(mensaje, valor_por_defecto=None):
    """Solicita un número entero al usuario con valor por defecto opcional."""
    entrada = input(mensaje).strip()
    if entrada == "" and valor_por_defecto is not None:
        return valor_por_defecto
    try:
        return int(entrada)
    except ValueError:
        print("Valor inválido. Se usará el valor por defecto.")
        return valor_por_defecto if valor_por_defecto is not None else 0


def _solicitar_cadena(mensaje, valor_por_defecto=""):
    """Solicita una cadena de texto al usuario con valor por defecto opcional."""
    entrada = input(mensaje).strip()
    return entrada if entrada != "" else valor_por_defecto


def _solicitar_datos_usuario():
    """Solicita al usuario los campos para crear o actualizar un usuario."""
    print("\nIngresa los datos del usuario (deja vacío para usar valor por defecto):")
    datos = {
        "name": _solicitar_cadena("Nombre: ", "Nuevo Usuario"),
        "username": _solicitar_cadena("Nombre de usuario: ", "nuevousuario"),
        "email": _solicitar_cadena("Email: ", "nuevo@correo.com"),
        "phone": _solicitar_cadena("Teléfono: ", "123-456-7890"),
        "website": _solicitar_cadena("Sitio web: ", "https://ejemplo.com"),
        "address": {
            "street": _solicitar_cadena("Calle: ", "Calle Principal"),
            "suite": _solicitar_cadena("Apartamento/Suite: ", "Apto. 1"),
            "city": _solicitar_cadena("Ciudad: ", "Ciudad Ejemplo"),
            "zipcode": _solicitar_cadena("Código postal: ", "12345"),
            "geo": {
                "lat": _solicitar_cadena("Latitud: ", "-37.3159"),
                "lng": _solicitar_cadena("Longitud: ", "81.1496"),
            },
        },
        "company": {
            "name": _solicitar_cadena("Nombre de la empresa: ", "Empresa Ejemplo"),
            "catchPhrase": _solicitar_cadena("Eslogan: ", "Soluciones integrales"),
            "bs": _solicitar_cadena("Objeto social: ", "aprovechar sinergias"),
        },
    }
    return datos


def _solicitar_id_usuario():
    """Solicita y valida un ID de usuario entre 1 y 10."""
    entrada = input(
        f"Ingresa el ID del usuario ({negocio_usuarios.USUARIO_ID_MIN}-{negocio_usuarios.USUARIO_ID_MAX}): "
    ).strip()
    try:
        usuario_id = int(entrada)
    except ValueError:
        print("ID inválido.")
        return None
    if not (negocio_usuarios.USUARIO_ID_MIN <= usuario_id <= negocio_usuarios.USUARIO_ID_MAX):
        print(f"El ID debe estar entre {negocio_usuarios.USUARIO_ID_MIN} y {negocio_usuarios.USUARIO_ID_MAX}.")
        return None
    return usuario_id


def ejecutar():
    """Ejecuta el submenú de usuarios."""
    while True:
        print("\n--- SUBMENÚ USUARIOS ---")
        print("1. Consultar todos los usuarios")
        print("2. Consultar un usuario por ID")
        print("3. Crear un usuario de prueba")
        print("4. Actualizar un usuario de prueba")
        print("5. Eliminar un usuario de prueba")
        print("6. Volver al menú principal")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            exitoso, datos = negocio_usuarios.obtener_todos_los_usuarios()
            if exitoso:
                _mostrar_tabla_usuarios(datos)
            else:
                print(datos.get("error"))

        elif opcion == "2":
            usuario_id = _solicitar_id_usuario()
            if usuario_id is None:
                continue
            exitoso, datos = negocio_usuarios.obtener_usuario_por_id(usuario_id)
            if exitoso:
                _mostrar_un_usuario(datos)
            else:
                print(datos.get("error"))

        elif opcion == "3":
            datos = _solicitar_datos_usuario()
            exitoso, respuesta = negocio_usuarios.crear_usuario(datos)
            if exitoso:
                print("Usuario creado (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_un_usuario(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "4":
            usuario_id = _solicitar_id_usuario()
            if usuario_id is None:
                continue
            datos = _solicitar_datos_usuario()
            exitoso, respuesta = negocio_usuarios.actualizar_usuario(usuario_id, datos)
            if exitoso:
                print("Usuario actualizado (respuesta de ejemplo de JSONPlaceholder).")
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
                _mostrar_un_usuario(respuesta)
            else:
                print(respuesta.get("error"))

        elif opcion == "5":
            usuario_id = _solicitar_id_usuario()
            if usuario_id is None:
                continue
            exitoso, respuesta = negocio_usuarios.eliminar_usuario(usuario_id)
            if exitoso:
                print(respuesta.get("mensaje"))
                print("Nota: los cambios no se guardan permanentemente en esta API de prueba.")
            else:
                print(respuesta.get("error"))

        elif opcion == "6":
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
