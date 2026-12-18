"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

import requests

from auxiliares.urls import todos_url

TIMEOUT_SEGUNDOS = 10
MIN_TODO_ID = 1
MAX_TODO_ID = 200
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


def get_todos():
    """Obtiene la lista de tareas desde la API."""
    try:
        respuesta = requests.get(todos_url, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener tareas: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudieron obtener las tareas (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return [], None

    datos = respuesta.json()
    if not isinstance(datos, list):
        return None, 'Formato inesperado al recibir las tareas.'

    return datos, None


def get_todo_by_id(todo_id):
    """Obtiene y devuelve una tarea por su ID."""
    valido, error = _validar_rango(
        todo_id, MIN_TODO_ID, MAX_TODO_ID, 'El ID de la tarea')
    if not valido:
        return None, error

    try:
        respuesta = requests.get(
            f'{todos_url}/{todo_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al obtener la tarea {todo_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo obtener la tarea {todo_id} (HTTP {respuesta.status_code}).'

    if not respuesta.content:
        return None, f'La API no devolvió la tarea {todo_id}.'

    datos = respuesta.json()
    if not isinstance(datos, dict):
        return None, 'Formato inesperado al recibir la tarea.'

    return datos, None


def create_todo(user_id, title, completed):
    """Crea una tarea asociada al usuario indicado."""
    valido, error = _validar_rango(
        user_id, MIN_USER_ID, MAX_USER_ID, 'El ID de usuario')
    if not valido:
        return None, error

    if not isinstance(completed, bool):
        return None, 'El estado completado debe ser booleano (True/False).'

    payload = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }

    try:
        respuesta = requests.post(
            todos_url, json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al crear la tarea: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo crear la tarea (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def update_todo(todo_id, user_id, title, completed):
    """Actualiza los datos de una tarea existente."""
    valido, error = _validar_rango(
        todo_id, MIN_TODO_ID, MAX_TODO_ID, 'El ID de la tarea')
    if not valido:
        return None, error

    valido, error = _validar_rango(
        user_id, MIN_USER_ID, MAX_USER_ID, 'El ID de usuario')
    if not valido:
        return None, error

    if not isinstance(completed, bool):
        return None, 'El estado completado debe ser booleano (True/False).'

    payload = {
        'id': todo_id,
        'userId': user_id,
        'title': title,
        'completed': completed
    }

    try:
        respuesta = requests.put(
            f'{todos_url}/{todo_id}', json=payload, timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return None, f'Error de conexión al actualizar la tarea {todo_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return None, f'No se pudo actualizar la tarea {todo_id} (HTTP {respuesta.status_code}).'

    datos = respuesta.json() if respuesta.content else payload
    return datos, None


def delete_todo(todo_id):
    """Elimina la tarea indicada por su ID."""
    valido, error = _validar_rango(
        todo_id, MIN_TODO_ID, MAX_TODO_ID, 'El ID de la tarea')
    if not valido:
        return False, error

    try:
        respuesta = requests.delete(
            f'{todos_url}/{todo_id}', timeout=TIMEOUT_SEGUNDOS)
    except requests.RequestException as exc:
        return False, f'Error de conexión al eliminar la tarea {todo_id}: {exc}'

    if not _respuesta_exitosa(respuesta):
        return False, f'No se pudo eliminar la tarea {todo_id} (HTTP {respuesta.status_code}).'

    return True, None
