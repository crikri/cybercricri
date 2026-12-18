"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares.menus import grupos
from presentacion.presentacion_albums import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_album_por_id,
    obtener_albums,
)
from presentacion.presentacion_comments import (
    actualizar_comment,
    crear_comment,
    eliminar_comment,
    obtener_comment_por_id,
    obtener_comments,
)
from presentacion.presentacion_photos import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photo_por_id,
    obtener_photos,
)
from presentacion.presentacion_posts import (
    actualizar_post,
    crear_post,
    eliminar_post,
    obtener_post_por_id,
    obtener_posts,
)
from presentacion.presentacion_todos import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todo_por_id,
    obtener_todos,
)
from presentacion.presentacion_users import (
    actualizar_user,
    crear_user,
    eliminar_user,
    obtener_user_por_id,
    obtener_users,
)

OPERACIONES_POR_GRUPO = {
    "posts": {
        "1": ("GET (todas)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST", crear_post),
        "4": ("PUT", actualizar_post),
        "5": ("DELETE", eliminar_post),
    },
    "comments": {
        "1": ("GET (todos)", obtener_comments),
        "2": ("GET por ID", obtener_comment_por_id),
        "3": ("POST", crear_comment),
        "4": ("PUT", actualizar_comment),
        "5": ("DELETE", eliminar_comment),
    },
    "albums": {
        "1": ("GET (todos)", obtener_albums),
        "2": ("GET por ID", obtener_album_por_id),
        "3": ("POST", crear_album),
        "4": ("PUT", actualizar_album),
        "5": ("DELETE", eliminar_album),
    },
    "photos": {
        "1": ("GET (todas)", obtener_photos),
        "2": ("GET por ID", obtener_photo_por_id),
        "3": ("POST", crear_photo),
        "4": ("PUT", actualizar_photo),
        "5": ("DELETE", eliminar_photo),
    },
    "todos": {
        "1": ("GET (todas)", obtener_todos),
        "2": ("GET por ID", obtener_todo_por_id),
        "3": ("POST", crear_todo),
        "4": ("PUT", actualizar_todo),
        "5": ("DELETE", eliminar_todo),
    },
    "users": {
        "1": ("GET (todos)", obtener_users),
        "2": ("GET por ID", obtener_user_por_id),
        "3": ("POST", crear_user),
        "4": ("PUT", actualizar_user),
        "5": ("DELETE", eliminar_user),
    },
}


def menu_operaciones(nombre_grupo, acciones):
    """Solicita y ejecuta una operación GET o CRUD para el grupo indicado."""
    while True:
        print(f"\n=== Operaciones de {nombre_grupo} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_principal():
    """Muestra los grupos de JSONPlaceholder y abre el submenú seleccionado."""
    opcion_salir = str(len(grupos) + 1)

    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print(f"{opcion_salir}. Salir")

        seleccion = input(
            f"Seleccione el grupo de datos [1-{opcion_salir}]: "
        ).strip()

        if seleccion == opcion_salir:
            print("Saliendo del programa...")
            return None

        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            acciones = OPERACIONES_POR_GRUPO.get(grupo.strip().lower())
            if acciones is not None:
                menu_operaciones(grupo, acciones)
            else:
                print(f"No hay operaciones configuradas para '{grupo}'.")
            continue

        print("Opción no válida. Intente nuevamente.")
