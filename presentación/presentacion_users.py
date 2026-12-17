"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_users,
    get_user_by_id,
    post_user,
    update_user,
    delete_user,
)


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")


def _solicitar_id_user():
    """Solicita un ID de usuario dentro del rango disponible."""
    while True:
        id_user = _solicitar_entero("Ingrese ID del usuario [1-10]: ")
        if 1 <= id_user <= 10:
            return id_user
        print("El ID del usuario debe estar entre 1 y 10.")


def _solicitar_direccion():
    """Solicita los campos del objeto anidado address."""
    return {
        "street": input("Calle: "),
        "suite": input("Departamento / Suite: "),
        "city": input("Ciudad: "),
        "zipcode": input("Código postal: "),
        "geo": {
            "lat": input("Latitud: "),
            "lng": input("Longitud: "),
        },
    }


def _solicitar_empresa():
    """Solicita los campos del objeto anidado company."""
    return {
        "name": input("Nombre de la empresa: "),
        "catchPhrase": input("Eslogan (catchPhrase): "),
        "bs": input("Giro / BS: "),
    }


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is None:
        return

    address = user.get("address", {})
    company = user.get("company", {})

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = [
        "Id",
        "Nombre",
        "Usuario",
        "Correo",
        "Dirección",
        "Teléfono",
        "Sitio Web",
        "Empresa",
    ]
    tabla_user.add_row([
        user["id"],
        user["name"],
        user["username"],
        user["email"],
        f"{address.get('street', '')}, {address.get('suite', '')}, {address.get('city', '')} ({address.get('zipcode', '')})",
        user["phone"],
        user["website"],
        f"{company.get('name', '')} - {company.get('catchPhrase', '')}",
    ])
    print(tabla_user)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    nombre = input("Nombre completo: ")
    usuario = input("Nombre de usuario: ")
    correo = input("Correo electrónico: ")
    direccion = _solicitar_direccion()
    telefono = input("Teléfono: ")
    sitio_web = input("Sitio web: ")
    empresa = _solicitar_empresa()

    post_user(nombre, usuario, correo, direccion, telefono, sitio_web, empresa)


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_user = _solicitar_id_user()
    nombre = input("Nuevo nombre completo: ")
    usuario = input("Nuevo nombre de usuario: ")
    correo = input("Nuevo correo electrónico: ")
    direccion = _solicitar_direccion()
    telefono = input("Nuevo teléfono: ")
    sitio_web = input("Nuevo sitio web: ")
    empresa = _solicitar_empresa()

    update_user(id_user, nombre, usuario, correo, direccion, telefono, sitio_web, empresa)


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    id_user = _solicitar_id_user()
    delete_user(id_user)