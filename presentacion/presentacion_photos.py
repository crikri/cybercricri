"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_photos import (
    create_photo,
    delete_photo,
    get_photo_by_id,
    get_photos,
    update_photo,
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


def _solicitar_limite(maximo, defecto=20):
    """Solicita cuántas fotos mostrar; Enter usa el valor por defecto."""
    while True:
        entrada = input(
            f'¿Cuántas fotos mostrar? [1-{maximo}] (Enter para {defecto}): '
        ).strip()
        if entrada == '':
            return defecto
        try:
            valor = int(entrada)
        except ValueError:
            print('Ingrese un número entero válido.')
            continue
        if 1 <= valor <= maximo:
            return valor
        print(f'El valor debe estar entre 1 y {maximo}.')


def _crear_tabla_photos():
    """Crea y configura una tabla base para mostrar fotos."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
    tabla.max_width = {
        'Id': 8,
        'Id Álbum': 8,
        'Título': 35,
        'URL': 40,
        'Miniatura': 40
    }
    return tabla


def obtener_photos():
    """Consulta las fotos en negocio y las muestra en una tabla."""
    photos, error = get_photos()
    if error:
        print(error)
        return

    if not photos:
        print('La API no devolvió fotos.')
        return

    limite = _solicitar_limite(len(photos))
    tabla_photos = _crear_tabla_photos()
    for photo in photos[:limite]:
        tabla_photos.add_row([
            photo.get('id'),
            photo.get('albumId'),
            photo.get('title'),
            photo.get('url'),
            photo.get('thumbnailUrl')
        ])
    print(tabla_photos)
    print(f'Mostrando {min(limite, len(photos))} de {len(photos)} fotos.')


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_photo = _solicitar_rango('Ingrese ID de la foto [1-5000]: ', 1, 5000)
    photo, error = get_photo_by_id(id_photo)
    if error:
        print(error)
        return

    tabla_photo = _crear_tabla_photos()
    tabla_photo.add_row([
        photo.get('id'),
        photo.get('albumId'),
        photo.get('title'),
        photo.get('url'),
        photo.get('thumbnailUrl')
    ])
    print(tabla_photo)


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    id_album = _solicitar_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    titulo = input('Título de la foto: ').strip()
    url = input('URL de la foto: ').strip()
    thumbnail_url = input('URL de la miniatura: ').strip()

    photo_creada, error = create_photo(id_album, titulo, url, thumbnail_url)
    if error:
        print(error)
        return

    print('Foto creada con éxito:')
    print(f'Info de la foto: {photo_creada}')


def actualizar_photo():
    """Solicita los datos de una foto y actualiza sus campos."""
    id_photo = _solicitar_rango('Ingrese ID de la foto [1-5000]: ', 1, 5000)
    id_album = _solicitar_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    titulo = input('Nuevo título de la foto: ').strip()
    url = input('Nueva URL de la foto: ').strip()
    thumbnail_url = input('Nueva URL de la miniatura: ').strip()

    photo_actualizada, error = update_photo(
        id_photo, id_album, titulo, url, thumbnail_url)
    if error:
        print(error)
        return

    print('Foto actualizada con éxito:')
    print(f'Info de la foto: {photo_actualizada}')


def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    id_photo = _solicitar_rango('Ingrese ID de la foto [1-5000]: ', 1, 5000)
    eliminado, error = delete_photo(id_photo)
    if error:
        print(error)
        return

    if eliminado:
        print(f'Foto {id_photo} eliminada con éxito.')
