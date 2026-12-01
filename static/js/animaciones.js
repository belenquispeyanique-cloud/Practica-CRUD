(function () {
  var reducirMovimiento = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function aparecerEscalonado() {
    var elementos = document.querySelectorAll('.tarjeta-carrera, .table tbody tr, .encabezado-seccion');
    elementos.forEach(function (el, i) {
      el.classList.add('entrada-animada');
      el.style.animationDelay = (i * 80) + 'ms';
    });
  }

  function contarNumeros() {
    if (reducirMovimiento) return;
    var badges = document.querySelectorAll('.badge-conteo');
    badges.forEach(function (badge) {
      var texto = badge.textContent.replace(/\D/g, '');
      var final = parseInt(texto, 10);
      if (isNaN(final) || final === 0) return;
      var inicio = performance.now();
      var duracion = 900;
      var icono = badge.querySelector('i');
      var prefijo = icono ? icono.outerHTML + ' ' : '';

      function paso(ahora) {
        var progreso = Math.min((ahora - inicio) / duracion, 1);
        var valor = Math.round(final * (1 - Math.pow(1 - progreso, 3)));
        badge.innerHTML = prefijo + valor;
        if (progreso < 1) requestAnimationFrame(paso);
      }
      requestAnimationFrame(paso);
    });
  }

  function escribirTitulo() {
    var titulo = document.querySelector('.hero-contenido h1');
    if (!titulo || reducirMovimiento) return;
    var texto = titulo.textContent.trim();
    titulo.textContent = '';
    titulo.classList.add('cursor-escritura');
    var i = 0;
    var intervalo = setInterval(function () {
      titulo.textContent = texto.slice(0, ++i);
      if (i >= texto.length) {
        clearInterval(intervalo);
        titulo.classList.remove('cursor-escritura');
      }
    }, 90);
  }

  function barraDeProgreso() {
    var barra = document.createElement('div');
    barra.className = 'barra-progreso';
    document.body.appendChild(barra);
    requestAnimationFrame(function () {
      barra.classList.add('barra-completa');
    });
    setTimeout(function () {
      barra.remove();
    }, 900);
  }

  function efectoRipple() {
    document.querySelectorAll('.btn').forEach(function (boton) {
      boton.addEventListener('click', function (e) {
        var onda = document.createElement('span');
        var rect = boton.getBoundingClientRect();
        var tamano = Math.max(rect.width, rect.height);
        onda.className = 'onda';
        onda.style.width = onda.style.height = tamano + 'px';
        onda.style.left = (e.clientX - rect.left - tamano / 2) + 'px';
        onda.style.top = (e.clientY - rect.top - tamano / 2) + 'px';
        boton.appendChild(onda);
        setTimeout(function () { onda.remove(); }, 600);
      });
    });
  }

  function iniciar() {
    if (!reducirMovimiento) {
      aparecerEscalonado();
      contarNumeros();
      escribirTitulo();
      barraDeProgreso();
      efectoRipple();
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', iniciar);
  } else {
    iniciar();
  }
})();