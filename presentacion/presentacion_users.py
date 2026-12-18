"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_users import (
    create_user,
    delete_user,
    get_user_by_id,
    get_users,
    update_user,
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


def _obtener_ciudad(user):
    """Extrae la ciudad desde el diccionario address de forma segura."""
    address = user.get('address')
    if isinstance(address, dict):
        return address.get('city', '')
    return ''


def _formatear_direccion(user):
    """Arma una cadena legible con la dirección completa del usuario."""
    address = user.get('address')
    if not isinstance(address, dict):
        return ''
    partes = [
        address.get('street', ''),
        address.get('suite', ''),
        address.get('city', ''),
        address.get('zipcode', '')
    ]
    return ', '.join(parte for parte in partes if parte)


def _obtener_empresa(user):
    """Extrae el nombre de la empresa desde el diccionario company."""
    company = user.get('company')
    if isinstance(company, dict):
        return company.get('name', '')
    return ''


def _crear_tabla_users(detalle=False):
    """Crea y configura una tabla para listado o detalle de usuarios."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    col_ubicacion = 'Dirección' if detalle else 'Ciudad'
    tabla.field_names = [
        'Id', 'Nombre', 'Usuario', 'Email',
        col_ubicacion, 'Teléfono', 'Sitio Web', 'Empresa'
    ]
    tabla.max_width = {
        'Id': 5,
        'Nombre': 22,
        'Usuario': 18,
        'Email': 25,
        col_ubicacion: 35 if detalle else 18,
        'Teléfono': 22,
        'Sitio Web': 20,
        'Empresa': 22
    }
    return tabla


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    users, error = get_users()
    if error:
        print(error)
        return

    if not users:
        print('La API no devolvió usuarios.')
        return

    tabla_users = _crear_tabla_users(detalle=False)
    for user in users:
        tabla_users.add_row([
            user.get('id'),
            user.get('name'),
            user.get('username'),
            user.get('email'),
            _obtener_ciudad(user),
            user.get('phone'),
            user.get('website'),
            _obtener_empresa(user)
        ])
    print(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_user = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    user, error = get_user_by_id(id_user)
    if error:
        print(error)
        return

    tabla_user = _crear_tabla_users(detalle=True)
    tabla_user.add_row([
        user.get('id'),
        user.get('name'),
        user.get('username'),
        user.get('email'),
        _formatear_direccion(user),
        user.get('phone'),
        user.get('website'),
        _obtener_empresa(user)
    ])
    print(tabla_user)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    nombre = input('Nombre completo: ').strip()
    usuario = input('Nombre de usuario: ').strip()
    email = input('Email: ').strip()
    telefono = input('Teléfono: ').strip()
    sitio_web = input('Sitio web: ').strip()
    calle = input('Calle (opcional): ').strip()
    ciudad = input('Ciudad (opcional): ').strip()
    empresa = input('Empresa (opcional): ').strip()

    user_creado, error = create_user(
        nombre, usuario, email, telefono, sitio_web, calle, ciudad, empresa
    )
    if error:
        print(error)
        return

    print('Usuario creado con éxito:')
    print(f'Info del usuario: {user_creado}')


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_user = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    nombre = input('Nuevo nombre completo: ').strip()
    usuario = input('Nuevo nombre de usuario: ').strip()
    email = input('Nuevo email: ').strip()
    telefono = input('Nuevo teléfono: ').strip()
    sitio_web = input('Nuevo sitio web: ').strip()
    calle = input('Nueva calle (opcional): ').strip()
    ciudad = input('Nueva ciudad (opcional): ').strip()
    empresa = input('Nueva empresa (opcional): ').strip()

    user_actualizado, error = update_user(
        id_user, nombre, usuario, email, telefono, sitio_web, calle, ciudad, empresa
    )
    if error:
        print(error)
        return

    print('Usuario actualizado con éxito:')
    print(f'Info del usuario: {user_actualizado}')


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    id_user = _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    eliminado, error = delete_user(id_user)
    if error:
        print(error)
        return

    if eliminado:
        print(f'Usuario {id_user} eliminado con éxito.')
