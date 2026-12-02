# Práctica 3: API REST con JWT, roles y CRUD de estudiantes

## Datos del estudiante

- **Apellidos:** Quispe Yanique
- **Nombres:** Belen
- **Paralelo:** [B - INF 133 - PROGRAMACION WEB III]
- **CI:** [14108598]
- **Fecha:** 01/12/2026

## Descripción

API REST desarrollada con Flask y MySQL (XAMPP) sobre las tablas `carreras`, `estudiantes` y `usuarios` de la base `academico1`. Implementa un CRUD de estudiantes en `/api/estudiantes`, autenticación con JWT (expiración de 30 minutos), control de acceso por roles y un login visual con panel según el rol.

## Permisos por rol

| Rol | Consultar (GET) | Crear (POST) | Editar (PUT) | Eliminar (DELETE) |
|---|:---:|:---:|:---:|:---:|
| Sin token | Sí | No | No | No |
| editor | Sí | Sí | Sí | No |
| admin | Sí | Sí | Sí | Sí |

## Tecnologías

- Python 3.10+
- Flask y flask-jwt-extended
- MySQL (XAMPP) con mysql-connector-python
- python-dotenv para la configuración
- Werkzeug para el cifrado de contraseñas
- Bootstrap 5 para la interfaz del login y el panel

## Ejecución

1. Enciende Apache y MySQL en XAMPP.
2. En phpMyAdmin, importa el archivo `academico1.sql` incluido en el repositorio.
3. Crea y activa el entorno virtual:

   ```powershell
   py -m venv env
   env\Scripts\activate
   ```

4. Instala las dependencias:

   ```powershell
   pip install -r requirements.txt
   ```

5. Crea un archivo `.env` en la raíz del proyecto con este contenido:

   ```
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=
   DB_NAME=academico1
   JWT_SECRET=clave-larga-y-secreta-para-la-practica
   ```

6. Registra los usuarios de prueba (solo una vez):

   ```powershell
   python crear_usuario.py
   ```

7. Ejecuta el servidor:

   ```powershell
   python app.py
   ```

8. Abre `http://127.0.0.1:5000/login` en el navegador.

## Usuarios de prueba

| Usuario | Contraseña | Rol |
|---|---|---|
| admin | admin123 | admin |
| editor | editor123 | editor |

## Endpoints de la API

| Ruta | Método | Función | Acceso |
|---|---|---|---|
| `/api/login` | POST | `login` | Público |
| `/api/estudiantes` | GET | `listar_estudiantes` | Público |
| `/api/estudiantes` | POST | `crear_estudiante` | editor, admin |
| `/api/estudiantes/<id>` | PUT | `editar_estudiante` | editor, admin |
| `/api/estudiantes/<id>` | DELETE | `eliminar_estudiante` | admin |

Para usar un endpoint protegido, envía el encabezado `Authorization: Bearer TU_TOKEN`, con el token que devuelve `/api/login`.

## Capturas de pruebas en Thunder Client

**1. Listar estudiantes sin protección (GET público)**

![Listar sin protección](capturas/ListarSinProteccion.png)

**2. Crear estudiante antes de aplicar protección (POST)**

![POST sin protección](capturas/PostSinProteccion.png)

**3. Error 400 al crear un estudiante con datos inválidos**

![POST con error 400](capturas/postsintokenerror400.png)

**4. Generar token JWT con el usuario admin**

![Token de admin](capturas/GenerarTokenAdmit.png)

**5. Crear estudiante con token válido (201)**

![POST con token](capturas/postcontoken200.png)

**6. Eliminar estudiante sin token (401)**

![DELETE sin token](capturas/EliminacionSinTokenError401.png)

**7. Eliminar estudiante con token de admin**

![DELETE con token](capturas/EliminacionconToken.png)

## Estructura del proyecto

```
practica_api_auth/
├── app.py
├── db.py
├── auth.py
├── crear_usuario.py
├── requirements.txt
├── README.md
├── LEEME.txt
├── academico1.sql
├── capturas/
├── static/
│   ├── css/estilos.css
│   └── js/
│       ├── sesion.js
│       └── panel.js
└── templates/
    ├── base.html
    ├── login.html
    └── panel.html
```