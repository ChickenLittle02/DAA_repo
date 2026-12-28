/* Reglas comunes de todas las partidas.
   Un error no deja avanzar. Cada partida admite cinco errores.
   Al quinto, la partida se pierde y hay que empezarla de nuevo. */

const MAX_ERRORES = 5;

function erroresDe(estado) {
  return estado && estado.errores ? estado.errores : 0;
}

function htmlMarcadorErrores(estado) {
  return "<p class=\"errores\">Errores: " + erroresDe(estado) + " de " + MAX_ERRORES +
    ". Un error no deja avanzar.</p>";
}

function htmlAvisoError(estado) {
  if (!estado || !estado.aviso) return "";
  return "<div class=\"aviso-error\">" +
    "<p><strong>Eso no avanza la partida.</strong> " + estado.aviso.porque + "</p>" +
    "<p>Qué deberías hacer: " + estado.aviso.queHacer + "</p>" +
    "<p>Llevas " + estado.aviso.errores + " de " + MAX_ERRORES + " errores.</p>" +
    "</div>";
}

function anotarError(estado, porque, queHacer) {
  estado.errores = erroresDe(estado) + 1;
  estado.aviso = {
    porque: porque,
    queHacer: queHacer,
    errores: estado.errores
  };
  estado.mensaje = porque;
  if (estado.errores >= MAX_ERRORES) {
    estado.fase = "derrota";
    estado.motivo = "Llegaste a " + MAX_ERRORES + " errores. " + porque +
      " Tienes que volver a empezar la partida.";
    estado.mensaje = estado.motivo;
    return true;
  }
  return false;
}

function limpiarAviso(estado) {
  if (estado) estado.aviso = null;
}

function textoReglaErrores() {
  return "En cada partida tienes cinco errores. Si te equivocas, la escena no avanza: te dice por qué eso está mal y qué deberías hacer. Al quinto error pierdes y tienes que empezar de nuevo.";
}
