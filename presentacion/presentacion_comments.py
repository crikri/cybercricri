"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_comments import (
    create_comment,
    delete_comment,
    get_comment_by_id,
    get_comments,
    update_comment,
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


def _crear_tabla_comments():
    """Crea y configura una tabla base para mostrar comentarios."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Post', 'Nombre', 'Email', 'Contenido']
    tabla.max_width = {
        'Id': 8,
        'Id Post': 8,
        'Nombre': 30,
        'Email': 30,
        'Contenido': 70
    }
    return tabla


def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    comments, error = get_comments()
    if error:
        print(error)
        return

    if not comments:
        print('La API no devolvió comentarios.')
        return

    tabla_comments = _crear_tabla_comments()
    for comment in comments:
        tabla_comments.add_row([
            comment.get('id'),
            comment.get('postId'),
            comment.get('name'),
            comment.get('email'),
            comment.get('body')
        ])
    print(tabla_comments)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comment = _solicitar_rango(
        'Ingrese ID del comentario [1-500]: ', 1, 500)
    comment, error = get_comment_by_id(id_comment)
    if error:
        print(error)
        return

    tabla_comment = _crear_tabla_comments()
    tabla_comment.add_row([
        comment.get('id'),
        comment.get('postId'),
        comment.get('name'),
        comment.get('email'),
        comment.get('body')
    ])
    print(tabla_comment)


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    id_post = _solicitar_rango('Ingrese ID del post [1-100]: ', 1, 100)
    nombre = input('Nombre del comentario: ').strip()
    email = input('Email: ').strip()
    contenido = input('Contenido del comentario: ').strip()

    comment_creado, error = create_comment(id_post, nombre, email, contenido)
    if error:
        print(error)
        return

    print('Comentario creado con éxito:')
    print(f'Info del comentario: {comment_creado}')


def actualizar_comment():
    """Solicita los datos de un comentario y actualiza sus campos."""
    id_comment = _solicitar_rango(
        'Ingrese ID del comentario [1-500]: ', 1, 500)
    id_post = _solicitar_rango('Ingrese ID del post [1-100]: ', 1, 100)
    nombre = input('Nuevo nombre del comentario: ').strip()
    email = input('Nuevo email: ').strip()
    contenido = input('Nuevo contenido del comentario: ').strip()

    comment_actualizado, error = update_comment(
        id_comment, id_post, nombre, email, contenido)
    if error:
        print(error)
        return

    print('Comentario actualizado con éxito:')
    print(f'Info del comentario: {comment_actualizado}')


def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    id_comment = _solicitar_rango(
        'Ingrese ID del comentario [1-500]: ', 1, 500)
    eliminado, error = delete_comment(id_comment)
    if error:
        print(error)
        return

    if eliminado:
        print(f'Comentario {id_comment} eliminado con éxito.')
