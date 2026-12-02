(function () {
  var cuerpo = document.getElementById('cuerpoTabla');
  var mensaje = document.getElementById('mensajePanel');
  var datos = window.sesion.datos();
  var rol = datos ? datos.rol : null;
  var usuario = datos ? datos.sub : '';

  document.getElementById('usuarioActual').textContent = usuario;
  document.getElementById('rolActual').textContent = rol;

  document.getElementById('btnSalir').addEventListener('click', window.sesion.cerrar);

  if (rol === 'editor' || rol === 'admin') {
    document.getElementById('btnNuevo').addEventListener('click', function () {
      mostrarMensaje('La creación de estudiantes se probará desde Thunder Client en esta práctica.', 'info');
    });
  } else {
    document.getElementById('btnNuevo').classList.add('d-none');
  }

  function mostrarMensaje(texto, tipo) {
    mensaje.className = 'alert alert-' + tipo;
    mensaje.textContent = texto;
  }

  function puedeEditar() {
    return rol === 'editor' || rol === 'admin';
  }

  function puedeEliminar() {
    return rol === 'admin';
  }

  function construirFila(estudiante) {
    var tr = document.createElement('tr');

    var tdNombre = document.createElement('td');
    tdNombre.innerHTML = '<span class="fw-semibold"></span>';
    tdNombre.querySelector('span').textContent = estudiante.apellido + ', ' + estudiante.nombre;

    var tdCorreo = document.createElement('td');
    tdCorreo.className = 'texto-suave';
    tdCorreo.textContent = estudiante.correo;

    var tdCarrera = document.createElement('td');
    tdCarrera.textContent = estudiante.carrera_nombre || '—';

    var tdAcciones = document.createElement('td');
    tdAcciones.className = 'text-end';
    var grupo = document.createElement('div');
    grupo.className = 'd-inline-flex gap-2';

    if (puedeEditar()) {
      var btnEditar = document.createElement('button');
      btnEditar.className = 'btn btn-sm btn-outline-info';
      btnEditar.innerHTML = '<i class="bi bi-pencil-square"></i> Editar';
      btnEditar.addEventListener('click', function () {
        mostrarMensaje('La edición se probará desde Thunder Client en esta práctica.', 'info');
      });
      grupo.appendChild(btnEditar);
    }

    if (puedeEliminar()) {
      var btnEliminar = document.createElement('button');
      btnEliminar.className = 'btn btn-sm btn-outline-danger';
      btnEliminar.innerHTML = '<i class="bi bi-trash"></i> Eliminar';
      btnEliminar.addEventListener('click', function () {
        mostrarMensaje('La eliminación se probará desde Thunder Client en esta práctica.', 'warning');
      });
      grupo.appendChild(btnEliminar);
    }

    if (!puedeEditar() && !puedeEliminar()) {
      grupo.innerHTML = '<span class="texto-suave small">Solo lectura</span>';
    }

    tdAcciones.appendChild(grupo);
    tr.appendChild(tdNombre);
    tr.appendChild(tdCorreo);
    tr.appendChild(tdCarrera);
    tr.appendChild(tdAcciones);
    return tr;
  }

  function cargarEstudiantes() {
    fetch('/api/estudiantes?pagina=1&por_pagina=100')
      .then(function (r) { return r.json(); })
      .then(function (respuesta) {
        cuerpo.innerHTML = '';
        if (!respuesta.estudiantes.length) {
          cuerpo.innerHTML = '<tr><td colspan="4" class="text-center texto-suave py-4">No hay estudiantes registrados.</td></tr>';
          return;
        }
        respuesta.estudiantes.forEach(function (e) {
          cuerpo.appendChild(construirFila(e));
        });
      })
      .catch(function () {
        mostrarMensaje('No se pudieron cargar los estudiantes.', 'danger');
      });
  }

  cargarEstudiantes();
})();