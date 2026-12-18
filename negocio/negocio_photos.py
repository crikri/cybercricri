"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests

from auxiliares.urls import photos_url

TIMEOUT_SEGUNDOS = 10
MIN_PHOTO_ID = 1
MAX_PHOTO_ID = 5000
MIN_ALBUM_ID = 1
MAX_ALBUM_ID = 100


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _validar_rango(valor, minimo, maximo, nombre):
    """Valida que un entero (no booleano) esté dentro del rango permitido."""
    if isinstance(valor, bool) or not isinstance(valor, int) or not (minimo <= valor <= maximo):
        return False, f'{nombre} debe estar entre {minimo} y {maximo}.'
    return True, None


def get_photos():
    """Obtiene la lista de fotos desde la API."""
    try:
        respuesta = requests.get(photos_url, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener fotos: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudieron obtener las fotos (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return [], None

    datos = respuesta.json()
    if not isinstance(datos, list):
        return None, 'Formato inesperado al recibir las fotos.'

    return datos, None


def get_photo_by_id(photo_id):
    """Obtiene y devuelve una foto por su ID."""
    valido, error = _validar_rango(
        photo_id, MIN_PHOTO_ID, MAX_PHOTO_ID, 'El ID de la foto')
    if not valido:
        return None, error

    try:
        respuesta = requests.get(
            f'{photos_url}/{photo_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener la foto {photo_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo obtener la foto {photo_id} (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return None, f'La API no devolvió la foto {photo_id}.'

    datos = respuesta.json()
    if not isinstance(datos, dict):
        return None, 'Formato inesperado al recibir la foto.'

    return datos, None


def create_photo(album_id, title, url, thumbnail_url):
    """Crea una foto asociada al álbum indicado."""
    valido, error = _validar_rango(
        album_id, MIN_ALBUM_ID, MAX_ALBUM_ID, 'El ID del álbum')
    if not valido:
        return None, error

    payload = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }

    try:
        respuesta = requests.post(
            photos_url, json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al crear la foto: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo crear la foto (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de una foto existente."""
    valido, error = _validar_rango(
        photo_id, MIN_PHOTO_ID, MAX_PHOTO_ID, 'El ID de la foto')
    if not valido:
        return None, error

    valido, error = _validar_rango(
        album_id, MIN_ALBUM_ID, MAX_ALBUM_ID, 'El ID del álbum')
    if not valido:
        return None, error

    payload = {
        'id': photo_id,
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }

    try:
        respuesta = requests.put(
            f'{photos_url}/{photo_id}', json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al actualizar la foto {photo_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo actualizar la foto {photo_id} (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    valido, error = _validar_rango(
        photo_id, MIN_PHOTO_ID, MAX_PHOTO_ID, 'El ID de la foto')
    if not valido:
        return False, error

    try:
        respuesta = requests.delete(
            f'{photos_url}/{photo_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return False, f'Error de conexión al eliminar la foto {photo_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return False, f'No se pudo eliminar la foto {photo_id} (HTTP {respuesta.status_code}).'

    return True, None
