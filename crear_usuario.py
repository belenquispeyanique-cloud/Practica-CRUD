from werkzeug.security import generate_password_hash
from mysql.connector import Error as MySQLError

import db

USUARIOS_INICIALES = [
    {"username": "admin", "password": "admin123", "rol": "admin"},
    {"username": "editor", "password": "editor123", "rol": "editor"},
]


def registrar_usuarios():
    for usuario in USUARIOS_INICIALES:
        if db.obtener_usuario(usuario["username"]) is not None:
            print(f"El usuario '{usuario['username']}' ya existe. Se omite.")
            continue

        hash_clave = generate_password_hash(usuario["password"])
        try:
            db.crear_usuario(usuario["username"], hash_clave, usuario["rol"])
            print(f"Usuario '{usuario['username']}' creado con rol '{usuario['rol']}'.")
        except MySQLError as error:
            print(f"Error al crear '{usuario['username']}': {error}")


if __name__ == "__main__":
    registrar_usuarios()