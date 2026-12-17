"""Menú principal y submenús de la aplicación API JSONPlaceholder.

Muestra el menú principal, abre el submenú correspondiente al grupo
seleccionado y coordina la presentación de cada recurso.
"""

from auxiliares import menus
from presentación import presentacion_albums
from presentación import presentacion_comments
from presentación import presentacion_posts
from presentación import presentacion_photos
from presentación import presentacion_todos
from presentación import presentacion_usuarios

# Recurso -> módulo de presentación que implementa su submenú
SUBMENUS = {
    "posts": presentacion_posts,
    "comments": presentacion_comments,
    "albums": presentacion_albums,
    "photos": presentacion_photos,
    "todos": presentacion_todos,
    "users": presentacion_usuarios,
}


def _mostrar_menu_principal():
    """Imprime el menú principal con los grupos de recursos disponibles."""
    print("\n========================================")
    print("   API JSONPlaceholder - Menú Principal")
    print("========================================")
    print("Selecciona un grupo de recursos:")
    for clave, recurso in menus.MENU_PRINCIPAL.items():
        if recurso is None:
            print(f"{clave}. Salir")
        else:
            print(f"{clave}. {recurso}")


def _abrir_submenú(recurso):
    """Abre el submenú del recurso indicado."""
    modulo = SUBMENUS.get(recurso)
    if modulo is None:
        print(f"\nEl recurso '{recurso}' no tiene un submenú asociado.")
        return
    modulo.ejecutar()


def ejecutar():
    """Bucle principal de la aplicación."""
    while True:
        _mostrar_menu_principal()
        opcion = input("\nSelecciona una opción: ").strip()

        if opcion not in menus.MENU_PRINCIPAL:
            print(menus.MSG_ERROR_OPCION)
            continue

        recurso = menus.MENU_PRINCIPAL[opcion]

        if recurso is None:
            # Opción de salir (última del menú)
            print(menus.MSG_SALIDA)
            break

        _abrir_submenú(recurso)
