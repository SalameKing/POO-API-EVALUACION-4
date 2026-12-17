"""Paquete de negocio: procesamiento de datos y peticiones a la API.

Exporta los módulos y funciones principales para facilitar su uso
desde otros módulos (paso 6 de la pauta).
"""

from . import negocio_posts
from . import negocio_comments
from . import negocio_albums
from . import negocio_photos
from . import negocio_todos
from . import negocio_usuarios

from .negocio_posts import (
    obtener_todos_los_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post,
    POST_ID_MIN,
    POST_ID_MAX,
)

from .negocio_comments import (
    obtener_todos_los_comentarios,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment,
    COMMENT_ID_MIN,
    COMMENT_ID_MAX,
)

from .negocio_albums import (
    obtener_todos_los_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album,
    ALBUM_ID_MIN,
    ALBUM_ID_MAX,
)

from .negocio_photos import (
    obtener_todas_las_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo,
    PHOTO_ID_MIN,
    PHOTO_ID_MAX,
)

from .negocio_todos import (
    obtener_todos_los_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo,
    TODO_ID_MIN,
    TODO_ID_MAX,
)

from .negocio_usuarios import (
    obtener_todos_los_usuarios,
    obtener_usuario_por_id,
    crear_usuario,
    actualizar_usuario,
    eliminar_usuario,
    USUARIO_ID_MIN,
    USUARIO_ID_MAX,
)
