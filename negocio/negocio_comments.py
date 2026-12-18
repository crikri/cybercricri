"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

import requests

from auxiliares.urls import comments_url

TIMEOUT_SEGUNDOS = 10
MIN_COMMENT_ID = 1
MAX_COMMENT_ID = 500
MIN_POST_ID = 1
MAX_POST_ID = 100


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _validar_rango(valor, minimo, maximo, nombre):
    """Valida que un entero (no booleano) esté dentro del rango permitido."""
    if isinstance(valor, bool) or not isinstance(valor, int) or not (minimo <= valor <= maximo):
        return False, f'{nombre} debe estar entre {minimo} y {maximo}.'
    return True, None


def get_comments():
    """Obtiene la lista de comentarios desde la API."""
    try:
        respuesta = requests.get(comments_url, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener comentarios: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudieron obtener los comentarios (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return [], None

    datos = respuesta.json()
    if not isinstance(datos, list):
        return None, 'Formato inesperado al recibir los comentarios.'

    return datos, None


def get_comment_by_id(comment_id):
    """Obtiene y devuelve un comentario por su ID."""
    valido, error = _validar_rango(
        comment_id, MIN_COMMENT_ID, MAX_COMMENT_ID, 'El ID del comentario')
    if not valido:
        return None, error

    try:
        respuesta = requests.get(
            f'{comments_url}/{comment_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener el comentario {comment_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo obtener el comentario {comment_id} (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return None, f'La API no devolvió el comentario {comment_id}.'

    datos = respuesta.json()
    if not isinstance(datos, dict):
        return None, 'Formato inesperado al recibir el comentario.'

    return datos, None


def create_comment(post_id, name, email, body):
    """Crea un comentario asociado al post indicado."""
    valido, error = _validar_rango(
        post_id, MIN_POST_ID, MAX_POST_ID, 'El ID del post')
    if not valido:
        return None, error

    payload = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }

    try:
        respuesta = requests.post(
            comments_url, json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al crear el comentario: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo crear el comentario (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza los datos de un comentario existente."""
    valido, error = _validar_rango(
        comment_id, MIN_COMMENT_ID, MAX_COMMENT_ID, 'El ID del comentario')
    if not valido:
        return None, error

    valido, error = _validar_rango(
        post_id, MIN_POST_ID, MAX_POST_ID, 'El ID del post')
    if not valido:
        return None, error

    payload = {
        'id': comment_id,
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }

    try:
        respuesta = requests.put(
            f'{comments_url}/{comment_id}', json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al actualizar el comentario {comment_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo actualizar el comentario {comment_id} (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    valido, error = _validar_rango(
        comment_id, MIN_COMMENT_ID, MAX_COMMENT_ID, 'El ID del comentario')
    if not valido:
        return False, error

    try:
        respuesta = requests.delete(
            f'{comments_url}/{comment_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return False, f'Error de conexión al eliminar el comentario {comment_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return False, f'No se pudo eliminar el comentario {comment_id} (HTTP {respuesta.status_code}).'

    return True, None
