import os

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import Error

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "academico1"),
    "charset": "utf8mb4",
}


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def listar_carreras():
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT c.id, c.nombre, c.descripcion,
                   COUNT(e.id) AS total_estudiantes
            FROM carreras c
            LEFT JOIN estudiantes e ON e.carrera_id = c.id
            GROUP BY c.id, c.nombre, c.descripcion
            ORDER BY c.nombre
            """
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def obtener_carrera(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, nombre, descripcion FROM carreras WHERE id = %s",
            (carrera_id,),
        )
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()


def existe_carrera(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT COUNT(*) FROM carreras WHERE id = %s",
            (carrera_id,),
        )
        return cursor.fetchone()[0] > 0
    finally:
        cursor.close()
        conn.close()


def existe_nombre_carrera(nombre, excluir_id=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        if excluir_id is None:
            cursor.execute(
                "SELECT COUNT(*) FROM carreras WHERE nombre = %s",
                (nombre,),
            )
        else:
            cursor.execute(
                "SELECT COUNT(*) FROM carreras WHERE nombre = %s AND id <> %s",
                (nombre, excluir_id),
            )
        return cursor.fetchone()[0] > 0
    finally:
        cursor.close()
        conn.close()


def crear_carrera(nombre, descripcion):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO carreras (nombre, descripcion) VALUES (%s, %s)",
            (nombre, descripcion),
        )
        conn.commit()
        return cursor.lastrowid
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def actualizar_carrera(carrera_id, nombre, descripcion):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE carreras SET nombre = %s, descripcion = %s WHERE id = %s",
            (nombre, descripcion, carrera_id),
        )
        conn.commit()
        return cursor.rowcount
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def contar_estudiantes_de_carrera(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT COUNT(*) FROM estudiantes WHERE carrera_id = %s",
            (carrera_id,),
        )
        return cursor.fetchone()[0]
    finally:
        cursor.close()
        conn.close()


def eliminar_carrera(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM carreras WHERE id = %s", (carrera_id,))
        conn.commit()
        return cursor.rowcount
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def listar_carreras_simple():
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nombre FROM carreras ORDER BY nombre")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def listar_estudiantes(busqueda=None, carrera_id=None, pagina=1, por_pagina=10):
    condiciones = []
    parametros = []

    if busqueda:
        condiciones.append("(e.apellido LIKE %s OR e.correo LIKE %s)")
        patron = f"%{busqueda}%"
        parametros.extend([patron, patron])

    if carrera_id:
        condiciones.append("e.carrera_id = %s")
        parametros.append(carrera_id)

    where = ""
    if condiciones:
        where = "WHERE " + " AND ".join(condiciones)

    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            f"SELECT COUNT(*) AS total FROM estudiantes e {where}",
            tuple(parametros),
        )
        total = cursor.fetchone()["total"]

        offset = (pagina - 1) * por_pagina
        cursor.execute(
            f"""
            SELECT e.id, e.nombre, e.apellido, e.correo, e.carrera_id,
                   c.nombre AS carrera_nombre
            FROM estudiantes e
            INNER JOIN carreras c ON c.id = e.carrera_id
            {where}
            ORDER BY e.apellido, e.nombre
            LIMIT %s OFFSET %s
            """,
            tuple(parametros + [por_pagina, offset]),
        )
        return cursor.fetchall(), total
    finally:
        cursor.close()
        conn.close()


def obtener_estudiante(estudiante_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT id, nombre, apellido, correo, carrera_id
            FROM estudiantes
            WHERE id = %s
            """,
            (estudiante_id,),
        )
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()


def existe_correo_estudiante(correo, excluir_id=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        if excluir_id is None:
            cursor.execute(
                "SELECT COUNT(*) FROM estudiantes WHERE correo = %s",
                (correo,),
            )
        else:
            cursor.execute(
                "SELECT COUNT(*) FROM estudiantes WHERE correo = %s AND id <> %s",
                (correo, excluir_id),
            )
        return cursor.fetchone()[0] > 0
    finally:
        cursor.close()
        conn.close()


def crear_estudiante(nombre, apellido, correo, carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO estudiantes (nombre, apellido, correo, carrera_id)
            VALUES (%s, %s, %s, %s)
            """,
            (nombre, apellido, correo, carrera_id),
        )
        conn.commit()
        return cursor.lastrowid
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def actualizar_estudiante(estudiante_id, nombre, apellido, correo, carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE estudiantes
            SET nombre = %s, apellido = %s, correo = %s, carrera_id = %s
            WHERE id = %s
            """,
            (nombre, apellido, correo, carrera_id, estudiante_id),
        )
        conn.commit()
        return cursor.rowcount
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def eliminar_estudiante(estudiante_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM estudiantes WHERE id = %s", (estudiante_id,))
        conn.commit()
        return cursor.rowcount
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def listar_estudiantes_de_carrera(carrera_id):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT id, nombre, apellido, correo
            FROM estudiantes
            WHERE carrera_id = %s
            ORDER BY apellido, nombre
            """,
            (carrera_id,),
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def obtener_usuario(username):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, username, password_hash, rol FROM usuarios WHERE username = %s",
            (username,),
        )
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()


def crear_usuario(username, password_hash, rol):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO usuarios (username, password_hash, rol)
            VALUES (%s, %s, %s)
            """,
            (username, password_hash, rol),
        )
        conn.commit()
        return cursor.lastrowid
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()