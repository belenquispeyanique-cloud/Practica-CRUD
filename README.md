# Práctica CRUD con Flask y MySQL

## Datos del estudiante

| Campo | Dato |
|---|---|
| **Apellidos** | Quispe Yanique |
| **Nombres** | Belen |
| **Paralelo** | "B" INF-133 PROGRAMACION WEB-III |
| **CI** | [14108598 lp] |
| **Fecha de entrega** | 30/11/2026 |

## Descripción

Aplicación web desarrollada con Flask y MySQL (XAMPP) que implementa un CRUD completo sobre dos tablas relacionadas: `carreras` y `estudiantes`. Incluye buscador, filtros, paginación, detalle de carrera, validaciones, página 404 personalizada y una gráfica de distribución de estudiantes.

## Tecnologías

- Python 3.10+
- Flask
- MySQL (XAMPP) con mysql-connector-python
- Bootstrap 5 y Bootstrap Icons
- Chart.js para la gráfica
- Animaciones con JavaScript puro

## Instrucciones rápidas

1. Importa `academico.sql` en phpMyAdmin.
2. Crea y activa el entorno virtual: `py -m venv env` y `env\Scripts\activate`.
3. Instala las dependencias: `pip install -r requirements.txt`.
4. Ejecuta `python app.py` y abre `http://127.0.0.1:5000`.

Las instrucciones completas están en `LEEME.txt`.

## Estructura

```
practica_crud_flask/
├── app.py
├── db.py
├── requirements.txt
├── LEEME.txt
├── README.md
├── academico.sql
├── static/
└── templates/
```"# Practica-CRUD" 
