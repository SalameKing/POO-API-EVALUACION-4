"""Punto de entrada de la aplicación API JSONPlaceholder.

Consume la API pública de prueba JSONPlaceholder para practicar peticiones
HTTP (GET, POST, PUT, DELETE) con distintos grupos de datos.

Ejecutar desde la carpeta del proyecto:

    python main.py

Requisito importante:
    python -m pip install requests prettytable

Por si no funciona: Ejecutar desde la terminal con el comando "Python main.py"
"""

from presentación import menu_api


def main():
    """Inicia la aplicación mostrando el menú principal."""
    menu_api.ejecutar()


if __name__ == "__main__":
    main()
