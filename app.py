import re
from math import ceil

from flask import Flask, render_template, request, redirect, url_for, flash, abort
from mysql.connector import Error as MySQLError

import db

app = Flask(__name__)
app.secret_key = "cambia-esta-clave-por-una-muy-larga-y-secreta"

POR_PAGINA = 10
PATRON_CORREO = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# ---------------------------------------------------------------
# Validaciones
# ---------------------------------------------------------------

def validar_carrera(nombre, descripcion, excluir_id=None):
    """Devuelve una lista con los errores encontrados (vacía si todo está bien)."""
    errores = []

    if not nombre:
        errores.append("El nombre de la carrera es obligatorio.")
    elif len(nombre) > 100:
        errores.append("El nombre de la carrera no puede tener más de 100 caracteres.")
    elif db.existe_nombre_carrera(nombre, excluir_id):
        errores.append("Ya existe una carrera con ese nombre.")

    if len(descripcion) > 255:
        errores.append("La descripción no puede tener más de 255 caracteres.")

    return errores


def validar_estudiante(datos, excluir_id=None):
    """Devuelve una lista con los errores encontrados (vacía si todo está bien)."""
    errores = []

    if not datos["nombre"]:
        errores.append("El nombre es obligatorio.")
    elif len(datos["nombre"]) > 80:
        errores.append("El nombre no puede tener más de 80 caracteres.")

    if not datos["apellido"]:
        errores.append("El apellido es obligatorio.")
    elif len(datos["apellido"]) > 80:
        errores.append("El apellido no puede tener más de 80 caracteres.")

    if not datos["correo"]:
        errores.append("El correo es obligatorio.")
    elif len(datos["correo"]) > 120:
        errores.append("El correo no puede tener más de 120 caracteres.")
    elif not PATRON_CORREO.match(datos["correo"]):
        errores.append("El correo no tiene un formato válido.")
    elif db.existe_correo_estudiante(datos["correo"], excluir_id):
        errores.append("Ya existe un estudiante registrado con ese correo.")

    if not datos["carrera_id"].isdigit():
        errores.append("Debes elegir una carrera.")
    elif db.obtener_carrera(int(datos["carrera_id"])) is None:
        errores.append("La carrera elegida no existe.")

    return errores


def datos_estudiante_desde_formulario():
    """Lee el formulario y limpia los valores (sin guardar nada todavía)."""
    return {
        "nombre": request.form.get("nombre", "").strip(),
        "apellido": request.form.get("apellido", "").strip(),
        "correo": request.form.get("correo", "").strip().lower(),
        "carrera_id": request.form.get("carrera_id", "").strip(),
    }


# ---------------------------------------------------------------
# Ruta principal
# ---------------------------------------------------------------

@app.route("/")
def inicio():
    return redirect(url_for("listar_carreras"))


# ---------------------------------------------------------------
# Carreras
# ---------------------------------------------------------------

@app.route("/carreras")
def listar_carreras():
    carreras = db.listar_carreras()
    return render_template("carreras/lista.html", carreras=carreras)


@app.route("/carreras/nueva", methods=["GET", "POST"])
def crear_carrera():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        descripcion = request.form.get("descripcion", "").strip()

        errores = validar_carrera(nombre, descripcion)
        if errores:
            for error in errores:
                flash(error, "danger")
            return render_template(
                "carreras/form.html",
                carrera={"nombre": nombre, "descripcion": descripcion},
                titulo="Nueva carrera",
                accion=url_for("crear_carrera"),
            )

        try:
            db.crear_carrera(nombre, descripcion)
        except MySQLError:
            flash("Ocurrió un error al guardar la carrera. Inténtalo de nuevo.", "danger")
            return render_template(
                "carreras/form.html",
                carrera={"nombre": nombre, "descripcion": descripcion},
                titulo="Nueva carrera",
                accion=url_for("crear_carrera"),
            )

        flash("Carrera creada correctamente.", "success")
        return redirect(url_for("listar_carreras"))

    return render_template(
        "carreras/form.html",
        carrera={"nombre": "", "descripcion": ""},
        titulo="Nueva carrera",
        accion=url_for("crear_carrera"),
    )

@app.route("/carreras/<int:id>")
def detalle_carrera(id):
    carrera = db.obtener_carrera(id)
    if carrera is None:
        abort(404)
    estudiantes = db.listar_estudiantes_de_carrera(id)
    return render_template(
        "carreras/detalle.html",
        carrera=carrera,
        estudiantes=estudiantes,
    )


@app.route("/carreras/<int:id>/editar", methods=["GET", "POST"])
def editar_carrera(id):
    carrera = db.obtener_carrera(id)
    if carrera is None:
        abort(404)

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        descripcion = request.form.get("descripcion", "").strip()

        errores = validar_carrera(nombre, descripcion, excluir_id=id)
        if errores:
            for error in errores:
                flash(error, "danger")
            return render_template(
                "carreras/form.html",
                carrera={"id": id, "nombre": nombre, "descripcion": descripcion},
                titulo="Editar carrera",
                accion=url_for("editar_carrera", id=id),
            )

        try:
            db.actualizar_carrera(id, nombre, descripcion)
        except MySQLError:
            flash("Ocurrió un error al actualizar la carrera. Inténtalo de nuevo.", "danger")
            return render_template(
                "carreras/form.html",
                carrera={"id": id, "nombre": nombre, "descripcion": descripcion},
                titulo="Editar carrera",
                accion=url_for("editar_carrera", id=id),
            )

        flash("Carrera actualizada correctamente.", "success")
        return redirect(url_for("listar_carreras"))

    return render_template(
        "carreras/form.html",
        carrera=carrera,
        titulo="Editar carrera",
        accion=url_for("editar_carrera", id=id),
    )


@app.route("/carreras/<int:id>/eliminar", methods=["POST"])
def eliminar_carrera(id):
    carrera = db.obtener_carrera(id)
    if carrera is None:
        abort(404)

    if db.contar_estudiantes_de_carrera(id) > 0:
        flash(
            f"No se puede eliminar «{carrera['nombre']}» porque tiene estudiantes inscritos.",
            "warning",
        )
        return redirect(url_for("listar_carreras"))

    try:
        db.eliminar_carrera(id)
    except MySQLError:
        flash("Ocurrió un error al eliminar la carrera.", "danger")
        return redirect(url_for("listar_carreras"))

    flash(f"Carrera «{carrera['nombre']}» eliminada.", "success")
    return redirect(url_for("listar_carreras"))


# ---------------------------------------------------------------
# Estudiantes
# ---------------------------------------------------------------

@app.route("/estudiantes")
def listar_estudiantes():
    busqueda = request.args.get("q", "").strip()
    carrera_id = request.args.get("carrera", type=int)
    pagina = request.args.get("pagina", 1, type=int)
    if pagina is None or pagina < 1:
        pagina = 1

    estudiantes, total = db.listar_estudiantes(
        busqueda=busqueda or None,
        carrera_id=carrera_id,
        pagina=pagina,
        por_pagina=POR_PAGINA,
    )
    total_paginas = max(1, ceil(total / POR_PAGINA))

    return render_template(
        "estudiantes/lista.html",
        estudiantes=estudiantes,
        carreras=db.listar_carreras_simple(),
        busqueda=busqueda,
        carrera_id=carrera_id,
        pagina=pagina,
        total=total,
        total_paginas=total_paginas,
    )


@app.route("/estudiantes/nuevo", methods=["GET", "POST"])
def crear_estudiante():
    carreras = db.listar_carreras_simple()

    if request.method == "POST":
        datos = datos_estudiante_desde_formulario()

        errores = validar_estudiante(datos)
        if errores:
            for error in errores:
                flash(error, "danger")
            return render_template(
                "estudiantes/form.html",
                estudiante=datos,
                carreras=carreras,
                titulo="Nuevo estudiante",
                accion=url_for("crear_estudiante"),
            )

        try:
            db.crear_estudiante(
                datos["nombre"], datos["apellido"], datos["correo"], int(datos["carrera_id"])
            )
        except MySQLError:
            flash("Ocurrió un error al guardar el estudiante. Inténtalo de nuevo.", "danger")
            return render_template(
                "estudiantes/form.html",
                estudiante=datos,
                carreras=carreras,
                titulo="Nuevo estudiante",
                accion=url_for("crear_estudiante"),
            )

        flash("Estudiante creado correctamente.", "success")
        return redirect(url_for("listar_estudiantes"))

    return render_template(
        "estudiantes/form.html",
        estudiante={"nombre": "", "apellido": "", "correo": "", "carrera_id": ""},
        carreras=carreras,
        titulo="Nuevo estudiante",
        accion=url_for("crear_estudiante"),
    )


@app.route("/estudiantes/<int:id>/editar", methods=["GET", "POST"])
def editar_estudiante(id):
    estudiante = db.obtener_estudiante(id)
    if estudiante is None:
        abort(404)

    carreras = db.listar_carreras_simple()

    if request.method == "POST":
        datos = datos_estudiante_desde_formulario()

        errores = validar_estudiante(datos, excluir_id=id)
        if errores:
            for error in errores:
                flash(error, "danger")
            datos["id"] = id
            return render_template(
                "estudiantes/form.html",
                estudiante=datos,
                carreras=carreras,
                titulo="Editar estudiante",
                accion=url_for("editar_estudiante", id=id),
            )

        try:
            db.actualizar_estudiante(
                id, datos["nombre"], datos["apellido"], datos["correo"], int(datos["carrera_id"])
            )
        except MySQLError:
            flash("Ocurrió un error al actualizar el estudiante. Inténtalo de nuevo.", "danger")
            datos["id"] = id
            return render_template(
                "estudiantes/form.html",
                estudiante=datos,
                carreras=carreras,
                titulo="Editar estudiante",
                accion=url_for("editar_estudiante", id=id),
            )

        flash("Estudiante actualizado correctamente.", "success")
        return redirect(url_for("listar_estudiantes"))

    return render_template(
        "estudiantes/form.html",
        estudiante=estudiante,
        carreras=carreras,
        titulo="Editar estudiante",
        accion=url_for("editar_estudiante", id=id),
    )


@app.route("/estudiantes/<int:id>/eliminar", methods=["POST"])
def eliminar_estudiante(id):
    estudiante = db.obtener_estudiante(id)
    if estudiante is None:
        abort(404)

    try:
        db.eliminar_estudiante(id)
    except MySQLError:
        flash("Ocurrió un error al eliminar el estudiante.", "danger")
        return redirect(url_for("listar_estudiantes"))

    flash(f"Estudiante «{estudiante['nombre']} {estudiante['apellido']}» eliminado.", "success")
    return redirect(url_for("listar_estudiantes"))

@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404
# ---------------------------------------------------------------
# Arranque
# ---------------------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)