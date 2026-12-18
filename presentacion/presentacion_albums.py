"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_albums import (
    create_album,
    delete_album,
    get_album_by_id,
    get_albums,
    update_album,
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


def _crear_tabla_albums():
    """Crea y configura una tabla base para mostrar álbumes."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título']
    tabla.max_width = {
        'Id': 10,
        'Id Usuario': 10,
        'Título': 60
    }
    return tabla


def obtener_albums():
    """Consulta los álbumes en negocio y los muestra en una tabla."""
    albums, error = get_albums()
    if error:
        print(error)
        return

    if not albums:
        print('La API no devolvió álbumes.')
        return

    tabla_albums = _crear_tabla_albums()
    for album in albums:
        tabla_albums.add_row([
            album.get('id'),
            album.get('userId'),
            album.get('title')
        ])
    print(tabla_albums)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    id_album = _solicitar_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    album, error = get_album_by_id(id_album)
    if error:
        print(error)
        return

    tabla_album = _crear_tabla_albums()
    tabla_album.add_row([
        album.get('id'),
        album.get('userId'),
        album.get('title')
    ])
    print(tabla_album)


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    id_usuario = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = input('Título del álbum: ').strip()

    album_creado, error = create_album(id_usuario, titulo)
    if error:
        print(error)
        return

    print('Álbum creado con éxito:')
    print(f'Info del álbum: {album_creado}')


def actualizar_album():
    """Solicita los datos de un álbum y actualiza sus campos."""
    id_album = _solicitar_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    id_usuario = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = input('Nuevo título del álbum: ').strip()

    album_actualizado, error = update_album(id_album, id_usuario, titulo)
    if error:
        print(error)
        return

    print('Álbum actualizado con éxito:')
    print(f'Info del álbum: {album_actualizado}')


def eliminar_album():
    """Solicita el ID de un álbum y lo elimina."""
    id_album = _solicitar_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    eliminado, error = delete_album(id_album)
    if error:
        print(error)
        return

    if eliminado:
        print(f'Álbum {id_album} eliminado con éxito.')
