# POO-API-EVALUACION-4
# Proyecto: API JSONPlaceholder

Estudiante: Benjamin Monsalve
Institución: INACAP
Carrera: Ingeniería en Ciberseguridad
Profesor: Erick Bailey
Sección: IEC-N2-C2
Evaluación 04 — Programación Orientada a Objetos

Proyecto desarrollado en Python para practicar peticiones HTTP
(flujo CRUD) contra [JSONPlaceholder](https://jsonplaceholder.typicode.com/),
una API pública de prueba.

## Estructura del proyecto

```text
proyecto_api_jsonplaceholder/
├── main.py                        # Punto de inicio de la aplicación
├── requirements.txt               # Dependencias (requests, prettytable)
├── README.md                      # Este archivo
├── auxiliares/                    # Funciones de ayuda y textos genéricos
│   ├── __init__.py
│   ├── urls.py                    # URLs de los recursos de la API
│   └── menus.py                   # Opciones numéricas y mensajes de los menús
├── negocio/                       # Procesamiento de datos y peticiones HTTP
│   ├── __init__.py
│   ├── negocio_posts.py           # Ejemplo de referencia (posts)
│   ├── negocio_comments.py        # comments
│   ├── negocio_albums.py          # albums
│   ├── negocio_photos.py          # photos
│   ├── negocio_todos.py           # todos
│   └── negocio_usuarios.py        # users
└── presentación/                  # Interacción con el usuario
    ├── __init__.py
    ├── menu_api.py                # Menú principal y apertura de submenús
    ├── presentacion_posts.py      # Presentación de posts (referencia)
    ├── presentacion_comments.py   # Presentación de comments
    ├── presentacion_albums.py     # Presentación de albums
    ├── presentacion_photos.py     # Presentación de photos
    ├── presentacion_todos.py      # Presentación de todos
    └── presentacion_usuarios.py   # Presentación de users
```

## Recursos implementados

Cada recurso tiene un submenú con las cinco operaciones CRUD:

| Recurso | Endpoint | GET todos | GET por ID | POST | PUT | DELETE |
| --- | --- | :-: | :-: | :-: | :-: | :-: |
| posts | `/posts` | ✅ | ✅ | ✅ | ✅ | ✅ |
| comments | `/comments` | ✅ | ✅ | ✅ | ✅ | ✅ |
| albums | `/albums` | ✅ | ✅ | ✅ | ✅ | ✅ |
| photos | `/photos` | ✅ | ✅ | ✅ | ✅ | ✅ |
| todos | `/todos` | ✅ | ✅ | ✅ | ✅ | ✅ |
| users | `/users` | ✅ | ✅ | ✅ | ✅ | ✅ |

Rangos de ID utilizados (según la API): posts 1-100, comments 1-500,
albums 1-100, photos 1-5000, todos 1-200, users 1-10.

## Requisitos

- Python 3
- `requests`
- `prettytable`

## Cómo ejecutar

Desde la carpeta del proyecto:

```bash
python main.py
```

Si tu sistema no tiene `pip` disponible, crea un entorno virtual e instala las dependencias:

```bash
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

En Windows:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

## Validaciones implementadas

- **Identificadores:** se rechazan entradas vacías y no numéricas, y se
  comprueba que el ID esté dentro del rango disponible del recurso.
  Una entrada incorrecta **nunca interrumpe la aplicación**: vuelve al submenú.
- **Opciones de menú:** cualquier opción fuera del menú muestra un mensaje
  y permite volver a intentarlo.
- **Campos numéricos:** si el valor ingresado no es un número entero se usa
  el valor por defecto y se informa al usuario.
- **Email (comments):** se valida el formato básico (nombre@dominio.com)
  antes de enviarlo a la API.
- **Booleano (todos):** el campo `completed` se solicita como `s/n` y se
  envía como `True` / `False`.
- **Respuestas HTTP:** se considera exitoso cualquier código 2xx
  (`200 <= status_code < 300`); los demás códigos se informan al usuario.
- **Fallos de conexión:** los errores de red, timeout y otros fallos de
  solicitud se capturan y se muestra un mensaje comprensible.

## Notas importantes

- JSONPlaceholder es una API de demostración: `POST`, `PUT` y `DELETE`
  devuelven respuestas de ejemplo, pero los cambios no se guardan
  permanentemente.
- En `users`, los campos `address` y `company` son objetos anidados; se
  muestran formateados en pantalla.
- La capa de negocio (peticiones HTTP) y la de presentación (interacción
  con el usuario) están separadas en carpetas independientes, respetando
  la organización por capas del proyecto original.
