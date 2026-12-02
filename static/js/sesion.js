(function () {
  function obtenerToken() {
    return localStorage.getItem('token');
  }

  function decodificarPayload(token) {
    try {
      var partes = token.split('.');
      var base64 = partes[1].replace(/-/g, '+').replace(/_/g, '/');
      return JSON.parse(decodeURIComponent(escape(atob(base64))));
    } catch (e) {
      return null;
    }
  }

  function tokenVigente(token) {
    var datos = decodificarPayload(token);
    if (!datos || !datos.exp) return false;
    return datos.exp * 1000 > Date.now();
  }

  window.sesion = {
    token: obtenerToken,
    datos: function () {
      var t = obtenerToken();
      return t ? decodificarPayload(t) : null;
    },
    activa: function () {
      var t = obtenerToken();
      return !!t && tokenVigente(t);
    },
    cerrar: function () {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
  };

  var rutaActual = window.location.pathname;
  if (rutaActual === '/panel' && !window.sesion.activa()) {
    window.sesion.cerrar();
  }
})();