import os
import re
from datetime import timedelta

from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token
from mysql.connector import Error as MySQLError
from werkzeug.security import check_password_hash
from dotenv import load_dotenv
from auth import roles_requeridos
from flask import Flask, request, jsonify, render_template, redirect, url_for

import db

load_dotenv()

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET", "clave-de-respaldo-cambiar")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)

jwt = JWTManager(app)

PATRON_CORREO = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def convertir_id(valor):
    if isinstance(valor, bool):
        return None
    if isinstance(valor, int):
        return valor
    if isinstance(valor, str) and valor.strip().isdigit():
        return int(valor.strip())
    return None


def limpiar_texto(valor):
    if valor is None:
        return ""
    return str(valor).strip()


def validar_estudiante(datos):
    errores = []

    nombre = limpiar_texto(datos.get("nombre"))
    apellido = limpiar_texto(datos.get("apellido"))
    correo = limpiar_texto(datos.get("correo")).lower()
    carrera_id = convertir_id(datos.get("carrera_id"))

    if not nombre:
        errores.append("El nombre es obligatorio.")
    elif len(nombre) > 80:
        errores.append("El nombre no puede tener más de 80 caracteres.")

    if not apellido:
        errores.append("El apellido es obligatorio.")
    elif len(apellido) > 80:
        errores.append("El apellido no puede tener más de 80 caracteres.")

    if not correo:
        errores.append("El correo es obligatorio.")
    elif len(correo) > 120:
        errores.append("El correo no puede tener más de 120 caracteres.")
    elif not PATRON_CORREO.match(correo):
        errores.append("El correo no tiene un formato válido.")

    if carrera_id is None:
        errores.append("La carrera es obligatoria y debe ser un número.")
    elif not db.existe_carrera(carrera_id):
        errores.append("La carrera indicada no existe.")

    limpio = {
        "nombre": nombre,
        "apellido": apellido,
        "correo": correo,
        "carrera_id": carrera_id,
    }
    return limpio, errores


def leer_json():
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        return None
    return datos


@app.route("/api/estudiantes", methods=["GET"])
def listar_estudiantes():
    busqueda = request.args.get("q", "").strip() or None
    carrera_id = convertir_id(request.args.get("carrera"))
    pagina = request.args.get("pagina", 1, type=int)
    por_pagina = request.args.get("por_pagina", 10, type=int)

    if pagina is None or pagina < 1:
        pagina = 1
    if por_pagina is None or por_pagina < 1 or por_pagina > 100:
        por_pagina = 10

    estudiantes, total = db.listar_estudiantes(
        busqueda=busqueda,
        carrera_id=carrera_id,
        pagina=pagina,
        por_pagina=por_pagina,
    )

    return jsonify({
        "total": total,
        "pagina": pagina,
        "por_pagina": por_pagina,
        "estudiantes": estudiantes,
    }), 200


@app.route("/api/estudiantes", methods=["POST"])
@roles_requeridos("editor", "admin")
def crear_estudiante():
    datos = leer_json()
    if datos is None:
        return jsonify({"error": "El cuerpo de la petición debe ser JSON válido."}), 400

    limpio, errores = validar_estudiante(datos)
    if errores:
        return jsonify({"error": "Datos inválidos.", "detalles": errores}), 400

    if db.existe_correo_estudiante(limpio["correo"]):
        return jsonify({"error": "Ya existe un estudiante con ese correo."}), 409

    nuevo_id = db.crear_estudiante(
        limpio["nombre"],
        limpio["apellido"],
        limpio["correo"],
        limpio["carrera_id"],
    )
    estudiante = db.obtener_estudiante(nuevo_id)
    return jsonify(estudiante), 201


@app.route("/api/estudiantes/<int:id>", methods=["PUT"])
@roles_requeridos("editor", "admin")
def editar_estudiante(id):
    if db.obtener_estudiante(id) is None:
        return jsonify({"error": "El estudiante no existe."}), 404

    datos = leer_json()
    if datos is None:
        return jsonify({"error": "El cuerpo de la petición debe ser JSON válido."}), 400

    limpio, errores = validar_estudiante(datos)
    if errores:
        return jsonify({"error": "Datos inválidos.", "detalles": errores}), 400

    if db.existe_correo_estudiante(limpio["correo"], excluir_id=id):
        return jsonify({"error": "Ya existe un estudiante con ese correo."}), 409

    db.actualizar_estudiante(
        id,
        limpio["nombre"],
        limpio["apellido"],
        limpio["correo"],
        limpio["carrera_id"],
    )
    return jsonify(db.obtener_estudiante(id)), 200


@app.route("/api/estudiantes/<int:id>", methods=["DELETE"])
@roles_requeridos("admin")
def eliminar_estudiante(id):
    if db.obtener_estudiante(id) is None:
        return jsonify({"error": "El estudiante no existe."}), 404

    db.eliminar_estudiante(id)
    return jsonify({"mensaje": "Estudiante eliminado correctamente.", "id": id}), 200


@app.errorhandler(400)
def error_400(error):
    return jsonify({"error": "Solicitud incorrecta."}), 400


@app.errorhandler(404)
def error_404(error):
    return jsonify({"error": "Recurso no encontrado."}), 404


@app.errorhandler(405)
def error_405(error):
    return jsonify({"error": "Método no permitido para esta ruta."}), 405


@app.errorhandler(MySQLError)
def error_base_datos(error):
    return jsonify({"error": "Error en la base de datos.", "detalle": str(error)}), 500


@app.route("/api/login", methods=["POST"])
def login():
    datos = leer_json()
    if datos is None:
        return jsonify({"error": "El cuerpo de la petición debe ser JSON válido."}), 400

    username = limpiar_texto(datos.get("username"))
    password = datos.get("password") or ""

    if not username or not password:
        return jsonify({"error": "Usuario y contraseña son obligatorios."}), 400

    usuario = db.obtener_usuario(username)
    if usuario is None or not check_password_hash(usuario["password_hash"], password):
        return jsonify({"error": "Credenciales incorrectas."}), 401

    token = create_access_token(
        identity=usuario["username"],
        additional_claims={"rol": usuario["rol"]},
    )
    return jsonify({"access_token": token}), 200

@app.route("/")
def inicio():
    return redirect(url_for("login_vista"))


@app.route("/login")
def login_vista():
    return render_template("login.html")


@app.route("/panel")
def panel_vista():
    return render_template("panel.html")

if __name__ == "__main__":
    app.run(debug=True)