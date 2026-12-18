"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests

from auxiliares.urls import users_url

TIMEOUT_SEGUNDOS = 10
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


def get_users():
    """Obtiene la lista de usuarios desde la API."""
    try:
        respuesta = requests.get(users_url, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener usuarios: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudieron obtener los usuarios (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return [], None

    datos = respuesta.json()
    if not isinstance(datos, list):
        return None, 'Formato inesperado al recibir los usuarios.'

    return datos, None


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    valido, error = _validar_rango(
        user_id, MIN_USER_ID, MAX_USER_ID, 'El ID de usuario')
    if not valido:
        return None, error

    try:
        respuesta = requests.get(
            f'{users_url}/{user_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener el usuario {user_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo obtener el usuario {user_id} (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return None, f'La API no devolvió el usuario {user_id}.'

    datos = respuesta.json()
    if not isinstance(datos, dict):
        return None, 'Formato inesperado al recibir el usuario.'

    return datos, None


def create_user(name, username, email, phone, website, street='', city='', company_name=''):
    """Crea un usuario con sus datos principales, dirección y empresa."""
    payload = {
        'name': name,
        'username': username,
        'email': email,
        'address': {
            'street': street,
            'city': city
        },
        'phone': phone,
        'website': website,
        'company': {
            'name': company_name
        }
    }

    try:
        respuesta = requests.post(
            users_url, json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al crear el usuario: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo crear el usuario (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def update_user(user_id, name, username, email, phone, website, street='', city='', company_name=''):
    """Actualiza los datos de un usuario existente."""
    valido, error = _validar_rango(
        user_id, MIN_USER_ID, MAX_USER_ID, 'El ID de usuario')
    if not valido:
        return None, error

    payload = {
        'id': user_id,
        'name': name,
        'username': username,
        'email': email,
        'address': {
            'street': street,
            'city': city
        },
        'phone': phone,
        'website': website,
        'company': {
            'name': company_name
        }
    }

    try:
        respuesta = requests.put(
            f'{users_url}/{user_id}', json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al actualizar el usuario {user_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo actualizar el usuario {user_id} (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    valido, error = _validar_rango(
        user_id, MIN_USER_ID, MAX_USER_ID, 'El ID de usuario')
    if not valido:
        return False, error

    try:
        respuesta = requests.delete(
            f'{users_url}/{user_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return False, f'Error de conexión al eliminar el usuario {user_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return False, f'No se pudo eliminar el usuario {user_id} (HTTP {respuesta.status_code}).'

    return True, None
