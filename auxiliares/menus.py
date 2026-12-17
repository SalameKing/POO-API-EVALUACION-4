"""Definición de las opciones numéricas de los menús de la aplicación.

Aquí guardamos los textos que se muestran en el menú principal y en cada
submenú, así como los mensajes de error que se reutilizan en varios lados.
De esta forma, los archivos de presentación solo se encargan de mostrar
la información y no de definirla.
"""

# Menú principal: número de opción -> nombre del recurso.
# El valor None indica que esa opción sale del programa.
MENU_PRINCIPAL = {
    "1": "posts",
    "2": "comments",
    "3": "albums",
    "4": "photos",
    "5": "todos",
    "6": "users",
    "7": None,  # Salir del programa
}

# Opciones del submenú de cada recurso (en orden: 1 a 5 son CRUD, 6 es volver).
# Todas son iguales porque cada recurso tiene las mismas 5 operaciones.
OPCIONES_SUBMENU = {
    "1": "GET - Consultar todos los registros",
    "2": "GET - Consultar un registro por ID",
    "3": "POST - Crear un registro de prueba",
    "4": "PUT - Actualizar un registro de prueba",
    "5": "DELETE - Eliminar un registro de prueba",
    "6": None,  # Volver al menú principal
}

# Mensajes genéricos usados en varios lugares de la aplicación.
MSG_ERROR_OPCION = "Opción no válida. Intenta de nuevo."
MSG_ERROR_ID = "El ID debe ser un número entero."
MSG_ID_FUERA_RANGO = "El ID debe estar entre {minimo} y {maximo}."
MSG_SALIDA = "Saliendo del programa... ¡Hasta luego!"
MSG_VOLVER = "Volviendo al menú principal..."
