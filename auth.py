from functools import wraps

from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt


def roles_requeridos(*roles):
    def decorador(funcion):
        @wraps(funcion)
        def envoltura(*args, **kwargs):
            try:
                verify_jwt_in_request()
            except Exception:
                return jsonify({"error": "Token ausente, inválido o expirado."}), 401

            rol = get_jwt().get("rol")
            if rol not in roles:
                return jsonify({"error": "No tienes permisos para esta acción."}), 403

            return funcion(*args, **kwargs)
        return envoltura
    return decorador