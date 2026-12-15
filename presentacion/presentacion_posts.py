"""Interfaz de usuario para las operaciones disponibles sobre posts."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_posts import (
    create_post,
    delete_post,
    get_post_by_id,
    get_posts,
    update_post,
)


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_rango(mensaje, minimo, maximo):
    """Solicita un entero dentro de un rango inclusivo."""
    while True:
        valor = _solicitar_entero(mensaje)
        if minimo <= valor <= maximo:
            return valor
        print(f'El valor debe estar entre {minimo} y {maximo}.')


def _crear_tabla_posts():
    """Crea y configura una tabla base para mostrar publicaciones."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla.max_width = {
        'Id': 10,
        'Id Usuario': 10,
        'Título': 30,
        'Contenido': 100
    }
    return tabla


def obtener_posts():
    """Consulta las publicaciones en negocio y las muestra en una tabla."""
    posts, error = get_posts()
    if error:
        print(error)
        return

    if not posts:
        print('La API no devolvió publicaciones.')
        return

    tabla_posts = _crear_tabla_posts()
    for post in posts:
        tabla_posts.add_row([
            post.get('id'),
            post.get('userId'),
            post.get('title'),
            post.get('body')
        ])
    print(tabla_posts)


def obtener_post_por_id():
    """Solicita un ID y muestra la publicación correspondiente."""
    id_post = _solicitar_rango(
        'Ingrese ID de la publicación [1-100]: ', 1, 100)
    post, error = get_post_by_id(id_post)
    if error:
        print(error)
        return

    tabla_post = _crear_tabla_posts()
    tabla_post.add_row([
        post.get('id'),
        post.get('userId'),
        post.get('title'),
        post.get('body')
    ])
    print(tabla_post)


def crear_post():
    """Solicita los datos requeridos y crea una publicación."""
    id_usuario = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = input('Título de la Publicación: ').strip()
    contenido = input('Contenido de la Publicación: ').strip()

    post_creado, error = create_post(id_usuario, titulo, contenido)
    if error:
        print(error)
        return

    print('Publicación creada con éxito:')
    print(f'Info de la publicación: {post_creado}')


def actualizar_post():
    """Solicita los datos de una publicación y actualiza sus campos."""
    id_post = _solicitar_rango(
        'Ingrese ID de la publicación [1-100]: ', 1, 100)
    id_usuario = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = input('Nuevo título de la Publicación: ').strip()
    contenido = input('Nuevo contenido de la Publicación: ').strip()

    post_actualizado, error = update_post(
        id_post, id_usuario, titulo, contenido)
    if error:
        print(error)
        return

    print('Publicación actualizada con éxito:')
    print(f'Info de la publicación: {post_actualizado}')


def eliminar_post():
    """Solicita el ID de una publicación y la elimina."""
    id_post = _solicitar_rango(
        'Ingrese ID de la publicación [1-100]: ', 1, 100)
    eliminado, error = delete_post(id_post)
    if error:
        print(error)
        return

    if eliminado:
        print(f'Publicación {id_post} eliminada con éxito.')
