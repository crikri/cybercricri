"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

import requests

from auxiliares.urls import albums_url

TIMEOUT_SEGUNDOS = 10
MIN_ALBUM_ID = 1
MAX_ALBUM_ID = 100
MIN_USER_ID = 1
MAX_USER_ID = 10


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _validar_rango(valor, minimo, maximo, nombre):
    """Valida que un entero (no booleano) esté dentro del rango permitido."""
    if isinstance(valor, bool) or not isinstance(valor, int) or not (minimo <= valor <= maximo):
        return False, f'{nombre} debe estar entre {minimo} y {maximo}.'
    return True, None


def get_albums():
    """Obtiene la lista de álbumes desde la API."""
    try:
        respuesta = requests.get(albums_url, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener álbumes: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudieron obtener los álbumes (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return [], None

    datos = respuesta.json()
    if not isinstance(datos, list):
        return None, 'Formato inesperado al recibir los álbumes.'

    return datos, None


def get_album_by_id(album_id):
    """Obtiene y devuelve un álbum por su ID."""
    valido, error = _validar_rango(
        album_id, MIN_ALBUM_ID, MAX_ALBUM_ID, 'El ID del álbum')
    if not valido:
        return None, error

    try:
        respuesta = requests.get(
            f'{albums_url}/{album_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener el álbum {album_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo obtener el álbum {album_id} (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return None, f'La API no devolvió el álbum {album_id}.'

    datos = respuesta.json()
    if not isinstance(datos, dict):
        return None, 'Formato inesperado al recibir el álbum.'

    return datos, None


def create_album(user_id, title):
    """Crea un álbum asociado al usuario indicado."""
    valido, error = _validar_rango(
        user_id, MIN_USER_ID, MAX_USER_ID, 'El ID de usuario')
    if not valido:
        return None, error

    payload = {
        'userId': user_id,
        'title': title
    }

    try:
        respuesta = requests.post(
            albums_url, json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al crear el álbum: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo crear el álbum (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def update_album(album_id, user_id, title):
    """Actualiza los datos de un álbum existente."""
    valido, error = _validar_rango(
        album_id, MIN_ALBUM_ID, MAX_ALBUM_ID, 'El ID del álbum')
    if not valido:
        return None, error

    valido, error = _validar_rango(
        user_id, MIN_USER_ID, MAX_USER_ID, 'El ID de usuario')
    if not valido:
        return None, error

    payload = {
        'id': album_id,
        'userId': user_id,
        'title': title
    }

    try:
        respuesta = requests.put(
            f'{albums_url}/{album_id}', json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al actualizar el álbum {album_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo actualizar el álbum {album_id} (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def delete_album(album_id):
    """Elimina el álbum indicado por su ID."""
    valido, error = _validar_rango(
        album_id, MIN_ALBUM_ID, MAX_ALBUM_ID, 'El ID del álbum')
    if not valido:
        return False, error

    try:
        respuesta = requests.delete(
            f'{albums_url}/{album_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return False, f'Error de conexión al eliminar el álbum {album_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return False, f'No se pudo eliminar el álbum {album_id} (HTTP {respuesta.status_code}).'

    return True, None
