(function () {
  document.querySelectorAll('.toast').forEach(function (toast) {
    new bootstrap.Toast(toast, { delay: 4500 }).show();
  });

  var modalEl = document.getElementById('modalConfirmar');
  if (!modalEl) return;

  var modal = new bootstrap.Modal(modalEl);
  var mensaje = document.getElementById('modalMensaje');
  var botonConfirmar = document.getElementById('btnConfirmarEliminar');
  var formPendiente = null;

  document.querySelectorAll('form.form-eliminar').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      formPendiente = form;
      mensaje.textContent = 'Se eliminará «' + form.dataset.nombre + '». Esta acción no se puede deshacer.';
      modal.show();
    });
  });

  botonConfirmar.addEventListener('click', function () {
    if (formPendiente) formPendiente.submit();
  });
})();