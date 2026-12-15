"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

import requests

from auxiliares.urls import posts_url

TIMEOUT_SEGUNDOS = 10
MIN_POST_ID = 1
MAX_POST_ID = 100


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _validar_id_post(post_id):
    """Valida que el ID de publicación esté en el rango permitido."""
    if not isinstance(post_id, int) or not (MIN_POST_ID <= post_id <= MAX_POST_ID):
        return False, f'El ID de la publicación debe estar entre {MIN_POST_ID} y {MAX_POST_ID}.'
    return True, None


def get_posts():
    """Obtiene la lista de publicaciones desde la API."""
    try:
        respuesta = requests.get(posts_url, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener publicaciones: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudieron obtener las publicaciones (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return [], None

    datos = respuesta.json()
    if not isinstance(datos, list):
        return None, 'Formato inesperado al recibir las publicaciones.'

    return datos, None


def get_post_by_id(post_id):
    """Obtiene y devuelve una publicación por su ID."""
    valido, error = _validar_id_post(post_id)
    if not valido:
        return None, error

    try:
        respuesta = requests.get(
            f'{posts_url}/{post_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener la publicación {post_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo obtener la publicación {post_id} (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return None, f'La API no devolvió la publicación {post_id}.'

    return respuesta.json(), None


def create_post(user_id, title, body):
    """Crea una publicación asociada al usuario indicado."""
    payload = {
        'userId': user_id,
        'title': title,
        'body': body
    }

    try:
        respuesta = requests.post(
            posts_url, json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al crear la publicación: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo crear la publicación (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def update_post(post_id, user_id, title, body):
    """Actualiza los datos de una publicación existente."""
    valido, error = _validar_id_post(post_id)
    if not valido:
        return None, error

    payload = {
        'id': post_id,
        'userId': user_id,
        'title': title,
        'body': body
    }

    try:
        respuesta = requests.put(
            f'{posts_url}/{post_id}', json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al actualizar la publicación {post_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo actualizar la publicación {post_id} (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def delete_post(post_id):
    """Elimina la publicación indicada por su ID."""
    valido, error = _validar_id_post(post_id)
    if not valido:
        return False, error

    try:
        respuesta = requests.delete(
            f'{posts_url}/{post_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return False, f'Error de conexión al eliminar la publicación {post_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return False, f'No se pudo eliminar la publicación {post_id} (HTTP {respuesta.status_code}).'

    return True, None
