"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_todos import (
    create_todo,
    delete_todo,
    get_todo_by_id,
    get_todos,
    update_todo,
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


def _solicitar_booleano(mensaje):
    """Solicita un valor booleano aceptando s/n o true/false."""
    while True:
        valor = input(mensaje).strip().lower()
        if valor in ('s', 'si', 'sí', 'true', '1'):
            return True
        if valor in ('n', 'no', 'false', '0'):
            return False
        print('Ingrese "s" para Sí o "n" para No.')


def _crear_tabla_todos():
    """Crea y configura una tabla base para mostrar tareas."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla.max_width = {
        'Id': 8,
        'Id Usuario': 10,
        'Título': 60,
        'Completada': 12
    }
    return tabla


def obtener_todos():
    """Consulta las tareas en negocio y las muestra en una tabla."""
    todos, error = get_todos()
    if error:
        print(error)
        return

    if not todos:
        print('La API no devolvió tareas.')
        return

    tabla_todos = _crear_tabla_todos()
    for todo in todos:
        estado = 'Sí' if todo.get('completed') else 'No'
        tabla_todos.add_row([
            todo.get('id'),
            todo.get('userId'),
            todo.get('title'),
            estado
        ])
    print(tabla_todos)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    id_todo = _solicitar_rango('Ingrese ID de la tarea [1-200]: ', 1, 200)
    todo, error = get_todo_by_id(id_todo)
    if error:
        print(error)
        return

    tabla_todo = _crear_tabla_todos()
    estado = 'Sí' if todo.get('completed') else 'No'
    tabla_todo.add_row([
        todo.get('id'),
        todo.get('userId'),
        todo.get('title'),
        estado
    ])
    print(tabla_todo)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    id_usuario = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = input('Título de la tarea: ').strip()
    completada = _solicitar_booleano('¿Está completada? [s/n]: ')

    todo_creado, error = create_todo(id_usuario, titulo, completada)
    if error:
        print(error)
        return

    print('Tarea creada con éxito:')
    print(f'Info de la tarea: {todo_creado}')


def actualizar_todo():
    """Solicita los datos de una tarea y actualiza sus campos."""
    id_todo = _solicitar_rango('Ingrese ID de la tarea [1-200]: ', 1, 200)
    id_usuario = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = input('Nuevo título de la tarea: ').strip()
    completada = _solicitar_booleano('¿Está completada? [s/n]: ')

    todo_actualizado, error = update_todo(
        id_todo, id_usuario, titulo, completada)
    if error:
        print(error)
        return

    print('Tarea actualizada con éxito:')
    print(f'Info de la tarea: {todo_actualizado}')


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    id_todo = _solicitar_rango('Ingrese ID de la tarea [1-200]: ', 1, 200)
    eliminado, error = delete_todo(id_todo)
    if error:
        print(error)
        return

    if eliminado:
        print(f'Tarea {id_todo} eliminada con éxito.')
