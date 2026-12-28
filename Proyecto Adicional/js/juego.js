/* El sitio es un juego por pantallas:
   portada → niveles → relato → partida → resultado.
   La portada y cada nivel se presentan como historia.
   En la partida el jugador decide, y esa decisión puede ganar o perder. */

const PASOS_ENVIO = [
  {
    id: "llegada",
    titulo: "La puerta se cierra",
    relato: "El archivo queda en silencio. Sobre el mostrador está el envío de esta guardia: un registro, dos números de catálogo y las piezas con las que van a hablar las tres noches."
  },
  {
    id: "expedientes",
    titulo: "La pila",
    relato: "Ocho expedientes, cada uno con sello y grosor. El sello sirve para comparar. El grosor sirve para cargar. Las dos medidas no se mezclan."
  },
  {
    id: "disputas",
    titulo: "La tabla en blanco",
    relato: "Al lado de la pila hay una tabla vacía. Más adelante, en El ciclo, cada casilla va a decir cuántas disputas tienen a ese expediente como el de más a la derecha en la fila de llegada."
  },
  {
    id: "firmas",
    titulo: "Las firmas",
    relato: "Nueve firmas de notario esperan en fila. Todavía nadie pregunta si alguno firmó más de la mitad. Primero hay que verlas."
  },
  {
    id: "lectores",
    titulo: "Los lectores",
    relato: "Vega, Ruiz, Sol y Paz esperan con duración y plazo. El orden en que los atiendas va a cambiar quién se pasa de la hora."
  },
  {
    id: "plano",
    titulo: "El plano",
    relato: "Seis salas y ocho pasillos. Cada pasillo aguanta un tope. El envío entra por el vestíbulo y tiene que salir por la otra puerta."
  },
  {
    id: "carritos",
    titulo: "Los carritos",
    relato: "Dos carritos vacíos. Los grosores de la pila suman 36. Cada carrito carga hasta 37. La meta que alguien anotó al margen es 15."
  }
];

const ENCARGOS = [
  { id: "sellos", texto: "Contar las disputas de sello", pieza: "pila" },
  { id: "grosores", texto: "Saber si un grupo cabe en el carrito", pieza: "carritos" },
  { id: "pasillos", texto: "Medir cuánto puede cruzar el archivo", pieza: "plano" }
];

const ESCRITORIOS = [
  { id: "pila", nombre: "La pila", detalle: "Aquí se comparan sellos." },
  { id: "carritos", nombre: "Los carritos", detalle: "Aquí se cargan grosores." },
  { id: "plano", nombre: "El plano", detalle: "Aquí se miden pasillos." }
];

const partida = {
  pantalla: "portada",
  nivel: null,
  pasoEnvio: 0,
  envio: null,
  ciclo: null,
  resultado: null,
  bitacora: bitacoraVacia()
};

function salaPorId(id) {
  return ENVIO.plano.salas.filter(function (s) { return s.id === id; })[0];
}

function irA(pantalla, nivel) {
  partida.pantalla = pantalla;
  if (nivel !== undefined) partida.nivel = nivel;
  pintar();
}

function htmlExpedientes() {
  let html = "<div class=\"pila\">";
  ENVIO.expedientes.forEach(function (e) {
    html +=
      "<article class=\"ficha\">" +
      "<div class=\"id\">" + e.id + "</div>" +
      "<div class=\"nombre\">" + e.nombre + "</div>" +
      "<div class=\"dato\">sello " + e.sello + "</div>" +
      "<div class=\"dato\">grosor " + e.grosor + "</div>" +
      "</article>";
  });
  html += "</div>";
  return html;
}

function htmlDisputas() {
  let html = "<table class=\"datos\"><thead><tr><th>posición</th><th>expediente</th><th>sello</th><th>disputas a la derecha</th></tr></thead><tbody>";
  ENVIO.expedientes.forEach(function (e, i) {
    const cuenta = partida.bitacora.envio.tablaDisputas.cuentas[i];
    html += "<tr><td>" + (i + 1) + "</td><td>" + e.nombre + "</td><td>" + e.sello + "</td><td>" +
      (cuenta === null ? "—" : cuenta) + "</td></tr>";
  });
  html += "</tbody></table>";
  return html;
}

function htmlFirmas() {
  let html = "<div class=\"firmas\">";
  ENVIO.firmas.forEach(function (nombre, i) {
    html += "<div class=\"firma\">" + (i + 1) + ". " + nombre + "</div>";
  });
  html += "</div>";
  return html;
}

function htmlLectores() {
  let html = "<div class=\"lectores\">";
  ENVIO.lectores.forEach(function (l) {
    html +=
      "<article class=\"lector\">" +
      "<div class=\"nombre\">" + l.nombre + "</div>" +
      "<div class=\"dato\">duración " + l.duracion + "</div>" +
      "<div class=\"dato\">plazo " + l.plazo + "</div>" +
      "</article>";
  });
  html += "</div>";
  return html;
}

function htmlPlano() {
  const ns = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("class", "plano");
  svg.setAttribute("viewBox", "0 0 700 400");
  svg.setAttribute("role", "img");
  svg.setAttribute("aria-label", "Plano del archivo con capacidades");

  ENVIO.plano.pasillos.forEach(function (p) {
    const a = salaPorId(p.de);
    const b = salaPorId(p.a);
    const linea = document.createElementNS(ns, "line");
    linea.setAttribute("class", "pasillo");
    linea.setAttribute("x1", a.x);
    linea.setAttribute("y1", a.y);
    linea.setAttribute("x2", b.x);
    linea.setAttribute("y2", b.y);
    svg.appendChild(linea);
    const cap = document.createElementNS(ns, "text");
    cap.setAttribute("class", "capacidad");
    cap.setAttribute("x", (a.x + b.x) / 2);
    cap.setAttribute("y", (a.y + b.y) / 2 - 6);
    cap.setAttribute("text-anchor", "middle");
    cap.textContent = String(p.capacidad);
    svg.appendChild(cap);
  });

  ENVIO.plano.salas.forEach(function (sala) {
    const g = document.createElementNS(ns, "g");
    const r = document.createElementNS(ns, "rect");
    r.setAttribute("class", "sala" +
      (sala.id === ENVIO.plano.fuente ? " fuente" : "") +
      (sala.id === ENVIO.plano.sumidero ? " sumidero" : ""));
    r.setAttribute("x", sala.x - 52);
    r.setAttribute("y", sala.y - 22);
    r.setAttribute("width", 104);
    r.setAttribute("height", 44);
    r.setAttribute("rx", 10);
    const t = document.createElementNS(ns, "text");
    t.setAttribute("class", "nombre-sala");
    t.setAttribute("x", sala.x);
    t.setAttribute("y", sala.y + 5);
    t.textContent = sala.nombre;
    g.appendChild(r);
    g.appendChild(t);
    svg.appendChild(g);
  });

  const caja = document.createElement("div");
  caja.appendChild(svg);
  return caja;
}

function htmlCarritos() {
  let html = "<div class=\"carritos\">";
  ENVIO.carritos.forEach(function (c) {
    html +=
      "<article class=\"carrito\">" +
      "<div class=\"nombre\">" + c.nombre + "</div>" +
      "<div class=\"dato\">capacidad " + c.capacidad + "</div>" +
      "<div class=\"dato\">carga vacía</div>" +
      "</article>";
  });
  html += "</div>";
  return html;
}

function reiniciarEnvio() {
  partida.pasoEnvio = 0;
  partida.envio = {
    fase: "recorrido",
    elegido: null,
    puestos: {},
    motivo: "",
    errores: 0,
    aviso: null,
    mensaje: ""
  };
}

function asegurarEnvio() {
  if (!partida.envio) reiniciarEnvio();
}

function encargoPorId(id) {
  return ENCARGOS.filter(function (e) { return e.id === id; })[0] || null;
}

function escritorioPorId(id) {
  return ESCRITORIOS.filter(function (e) { return e.id === id; })[0] || null;
}

function pintarPortada() {
  const raiz = document.getElementById("pantalla");
  raiz.innerHTML =
    "<section class=\"portada panel\">" +
    "<p class=\"sello-noche\">Guardia nocturna</p>" +
    "<h2>El archivo ya cerró</h2>" +
    "<p class=\"historia\">Cierras la puerta y el mostrador sigue ocupado. Hay una pila de expedientes, una fila de firmas, lectores que miran el reloj, un plano con pasillos estrechos y dos carritos vacíos. Esta noche eres quien tiene que dejar el envío en orden.</p>" +
    "<p class=\"historia\">Hay niveles, y cada nivel es un sello: una pregunta distinta sobre esas mismas piezas. Entras, eliges por dónde empezar, lees la historia de esa sala y juegas. En la partida tomas decisiones. Si eliges bien, el sello se marca. " + textoReglaErrores() + "</p>" +
    "<p class=\"historia\">Al terminar vas a ver si la partida quedó cerrada, si ganaste y, cuando haya sello, si la bitácora guardó lo que ocurrió. La prueba de cada noche la escribes tú, a mano.</p>" +
    "<div class=\"acciones\">" +
    "<button type=\"button\" class=\"principal\" id=\"btnEntrar\">Elegir un nivel</button>" +
    "<button type=\"button\" id=\"btnVerEnvio\">Conocer el envío</button>" +
    "</div>" +
    "</section>";
  document.getElementById("btnEntrar").addEventListener("click", function () { irA("niveles"); });
  document.getElementById("btnVerEnvio").addEventListener("click", function () { irA("briefing", "archivo"); });
}

function pintarNiveles() {
  const raiz = document.getElementById("pantalla");
  let html = "<section class=\"panel\"><h2>Las salas de esta guardia</h2><p class=\"historia\">Cada tarjeta abre una historia. Las salas abiertas se pueden jugar ahora. Las demás ya cuentan de qué van, y se abren más adelante.</p>";
  html += "<button type=\"button\" class=\"tarjeta-nivel abierto\" data-nivel=\"archivo\"><h3>Conocer el envío</h3><p>Recorre el mostrador y deja cada encargo en la pieza que le toca.</p><span class=\"marca\">" + textoEstado("archivo") + "</span></button>";
  NOCHES.forEach(function (noche) {
    html += "<h3 class=\"subtitulo\">" + noche.nombre + "</h3><div class=\"rejilla-niveles\">";
    noche.sellos.forEach(function (sello) {
      const estado = estadoNivel(sello.id);
      const nivel = nivelPorId(sello.id);
      const relato = nivel && nivel.historia ? nivel.historia[0] : sello.capitulo;
      const corte = relato.indexOf(". ");
      const gancho = corte === -1 ? relato : relato.slice(0, corte + 1);
      html +=
        "<button type=\"button\" class=\"tarjeta-nivel " + estado + "\" data-nivel=\"" + sello.id + "\">" +
        "<h3>" + sello.nombre + "</h3>" +
        "<p>" + gancho + "</p>" +
        "<span class=\"marca\">" + textoEstado(sello.id) + "</span>" +
        "</button>";
    });
    html += "</div>";
  });
  html += "</section>";
  raiz.innerHTML = html;
  raiz.querySelectorAll("[data-nivel]").forEach(function (boton) {
    boton.addEventListener("click", function () {
      irA("briefing", boton.getAttribute("data-nivel"));
    });
  });
}

function pintarBriefing() {
  const nivel = nivelPorId(partida.nivel);
  const raiz = document.getElementById("pantalla");
  if (!nivel) {
    irA("niveles");
    return;
  }
  raiz.innerHTML =
    "<section class=\"panel briefing\">" +
    "<p class=\"sello-noche\">" + nivel.noche + "</p>" +
    "<h2>" + nivel.nombre + "</h2>" +
    htmlHistoria(nivel.historia) +
    "<p class=\"historia\">" + textoReglaErrores() + "</p>" +
    "<div class=\"acciones\">" +
    "<button type=\"button\" id=\"btnVolverNiveles\">Volver a las salas</button>" +
    (nivel.jugable
      ? "<button type=\"button\" class=\"principal\" id=\"btnJugar\">Entrar a jugar</button>"
      : "<button type=\"button\" disabled>Esta sala todavía no se abre</button>") +
    "</div>" +
    "</section>";
  document.getElementById("btnVolverNiveles").addEventListener("click", function () { irA("niveles"); });
  if (nivel.jugable) {
    document.getElementById("btnJugar").addEventListener("click", function () {
      if (nivel.id === "ciclo") {
        reiniciarCiclo();
        irA("juego", "ciclo");
      } else {
        reiniciarEnvio();
        irA("juego", "archivo");
      }
    });
  }
}

function cerrarEnvio(resultado) {
  partida.resultado = resultado;
  irA("resultado");
}

function pintarEncargos() {
  const envio = partida.envio;
  const raiz = document.getElementById("pantalla");
  let html =
    "<section class=\"panel\">" +
    "<p class=\"sello-noche\">Conocer el envío</p>" +
    "<h2>Tres encargos sobre la mesa</h2>" +
    "<p class=\"historia\">El archivero de la guardia anterior te deja tres notas. Cada una se resuelve en una pieza distinta. Elige una nota y después el escritorio que le corresponde. Si las cruzas, la noche empieza torcida.</p>" +
    "<p class=\"objetivo\">Toma una nota y ponla en el escritorio correcto. Un cruce no avanza y cuenta como error.</p>" +
    htmlMarcadorErrores(envio) +
    htmlAvisoError(envio) +
    "<div class=\"encargos\">";
  ENCARGOS.forEach(function (encargo) {
    const puesto = envio.puestos[encargo.id];
    const clase = "encargo" + (envio.elegido === encargo.id ? " elegido" : "") + (puesto ? " puesto" : "");
    html +=
      "<button type=\"button\" class=\"" + clase + "\" data-encargo=\"" + encargo.id + "\"" +
      (puesto ? " disabled" : "") + ">" +
      "<strong>" + encargo.texto + "</strong>" +
      (puesto ? "<span>Quedó en " + escritorioPorId(puesto).nombre + "</span>" : "<span>Todavía sin escritorio</span>") +
      "</button>";
  });
  html += "</div><div class=\"escritorios\">";
  ESCRITORIOS.forEach(function (mesa) {
    html +=
      "<button type=\"button\" class=\"escritorio\" data-mesa=\"" + mesa.id + "\">" +
      "<strong>" + mesa.nombre + "</strong><span>" + mesa.detalle + "</span></button>";
  });
  html +=
    "</div>" +
    "<div class=\"acciones\">" +
    "<button type=\"button\" id=\"btnEnvioAtras\">Volver a mirar el envío</button>" +
    "<button type=\"button\" id=\"btnSalirNivel\">Salir del nivel</button>" +
    "</div></section>";
  raiz.innerHTML = html;

  raiz.querySelectorAll("[data-encargo]").forEach(function (boton) {
    boton.addEventListener("click", function () {
      envio.elegido = boton.getAttribute("data-encargo");
      pintar();
    });
  });
  raiz.querySelectorAll("[data-mesa]").forEach(function (boton) {
    boton.addEventListener("click", function () {
      if (!envio.elegido) return;
      const encargo = encargoPorId(envio.elegido);
      const mesa = boton.getAttribute("data-mesa");
      if (encargo.pieza !== mesa) {
        const perdio = anotarError(
          envio,
          "Pusiste «" + encargo.texto + "» en " + escritorioPorId(mesa).nombre + ". Ese encargo no se resuelve ahí.",
          "Deja esa nota en " + escritorioPorId(encargo.pieza).nombre + ", que es la pieza que le toca."
        );
        envio.elegido = encargo.id;
        if (perdio) {
          cerrarEnvio({
            nivel: "archivo",
            terminada: true,
            gano: false,
            perdio: true,
            titulo: "Perdiste el recorrido",
            detalle: envio.motivo
          });
        } else {
          pintar();
        }
        return;
      }
      envio.puestos[encargo.id] = mesa;
      envio.elegido = null;
      limpiarAviso(envio);
      const listos = ENCARGOS.every(function (e) { return envio.puestos[e.id]; });
      if (listos) {
        envio.fase = "fin";
        cerrarEnvio({
          nivel: "archivo",
          terminada: true,
          gano: true,
          perdio: false,
          titulo: "Ganaste el recorrido del envío",
          detalle: "Dejaste cada encargo en la pieza que le toca. Este recorrido no marca un sello. Elige una sala para seguir la noche."
        });
        return;
      }
      pintar();
    });
  });
  document.getElementById("btnEnvioAtras").addEventListener("click", function () {
    envio.fase = "recorrido";
    partida.pasoEnvio = PASOS_ENVIO.length - 1;
    pintar();
  });
  document.getElementById("btnSalirNivel").addEventListener("click", function () {
    cerrarEnvio({
      nivel: "archivo",
      terminada: false,
      gano: false,
      perdio: false,
      titulo: "Saliste antes de terminar",
      detalle: "El recorrido del envío quedó a medias. Puedes volver a entrar cuando quieras."
    });
  });
}

function pintarJuegoEnvio() {
  asegurarEnvio();
  if (partida.envio.fase === "encargos") {
    pintarEncargos();
    return;
  }
  const paso = PASOS_ENVIO[partida.pasoEnvio];
  const raiz = document.getElementById("pantalla");
  raiz.innerHTML =
    "<section class=\"panel\">" +
    "<p class=\"sello-noche\">Conocer el envío</p>" +
    "<h2>" + paso.titulo + "</h2>" +
    "<p class=\"historia\">" + paso.relato + "</p>" +
    "<div id=\"escena\"></div>" +
    "<p class=\"nota\">Paso " + (partida.pasoEnvio + 1) + " de " + (PASOS_ENVIO.length + 1) + "</p>" +
    "<div class=\"acciones\">" +
    "<button type=\"button\" id=\"btnEnvioAtras\">Paso anterior</button>" +
    "<button type=\"button\" class=\"principal\" id=\"btnEnvioPaso\">" +
    (partida.pasoEnvio === PASOS_ENVIO.length - 1 ? "Ver los encargos" : "Seguir mirando") +
    "</button>" +
    "<button type=\"button\" id=\"btnSalirNivel\">Salir del nivel</button>" +
    "</div>" +
    "</section>";

  const escena = document.getElementById("escena");
  if (paso.id === "llegada") escena.innerHTML = "<p>Registro: <strong>" + ENVIO.registro + "</strong>. Catálogo: " + ENVIO.catalogo.join(" y ") + ".</p>";
  else if (paso.id === "expedientes") escena.innerHTML = htmlExpedientes();
  else if (paso.id === "disputas") escena.innerHTML = htmlDisputas();
  else if (paso.id === "firmas") escena.innerHTML = htmlFirmas();
  else if (paso.id === "lectores") escena.innerHTML = htmlLectores();
  else if (paso.id === "plano") escena.appendChild(htmlPlano());
  else if (paso.id === "carritos") escena.innerHTML = htmlCarritos();

  document.getElementById("btnEnvioAtras").disabled = partida.pasoEnvio === 0;
  document.getElementById("btnEnvioAtras").addEventListener("click", function () {
    if (partida.pasoEnvio > 0) {
      partida.pasoEnvio -= 1;
      pintar();
    }
  });
  document.getElementById("btnEnvioPaso").addEventListener("click", function () {
    if (partida.pasoEnvio < PASOS_ENVIO.length - 1) {
      partida.pasoEnvio += 1;
      pintar();
    } else {
      partida.envio.fase = "encargos";
      pintar();
    }
  });
  document.getElementById("btnSalirNivel").addEventListener("click", function () {
    cerrarEnvio({
      nivel: "archivo",
      terminada: false,
      gano: false,
      perdio: false,
      titulo: "Saliste antes de terminar",
      detalle: "El recorrido del envío quedó a medias. Puedes volver a entrar cuando quieras."
    });
  });
}

function pintarJuego() {
  if (partida.nivel === "ciclo") {
    pintarCiclo();
    return;
  }
  pintarJuegoEnvio();
}

function pintarResultado() {
  const r = partida.resultado || {
    terminada: false,
    gano: false,
    perdio: false,
    titulo: "No hay resultado",
    detalle: "Todavía no hay una partida cerrada."
  };
  const clase = r.gano ? "gano" : (r.perdio ? "perdio" : (r.terminada ? "termino" : "incompleta"));
  const raiz = document.getElementById("pantalla");
  raiz.innerHTML =
    "<section class=\"panel resultado " + clase + "\">" +
    "<p class=\"sello-noche\">Resultado</p>" +
    "<h2>" + r.titulo + "</h2>" +
    "<ul class=\"marcador\">" +
    "<li><strong>Partida terminada:</strong> " + (r.terminada ? "sí" : "no") + "</li>" +
    "<li><strong>Ganaste:</strong> " + (r.gano ? "sí" : "no") + "</li>" +
    "<li><strong>Perdiste:</strong> " + (r.perdio ? "sí" : "no") + "</li>" +
    "<li><strong>Sello ganado:</strong> " + (r.nivel === "ciclo" && r.gano ? "sí" : "no") + "</li>" +
    "</ul>" +
    "<p class=\"historia\">" + r.detalle + "</p>" +
    "<div class=\"acciones\">" +
    "<button type=\"button\" class=\"principal\" id=\"btnOtraVez\">Volver a las salas</button>" +
    (r.nivel === "ciclo" ? "<button type=\"button\" id=\"btnRejugar\">Jugar El ciclo otra vez</button>" : "") +
    (r.nivel === "archivo" ? "<button type=\"button\" id=\"btnRejugarEnvio\">Recorrer el envío otra vez</button>" : "") +
    "<button type=\"button\" id=\"btnExportarResultado\">Exportar bitácora</button>" +
    "</div>" +
    "</section>";
  document.getElementById("btnOtraVez").addEventListener("click", function () { irA("niveles"); });
  const rejugar = document.getElementById("btnRejugar");
  if (rejugar) {
    rejugar.addEventListener("click", function () {
      reiniciarCiclo();
      irA("briefing", "ciclo");
    });
  }
  const rejugarEnvio = document.getElementById("btnRejugarEnvio");
  if (rejugarEnvio) {
    rejugarEnvio.addEventListener("click", function () {
      reiniciarEnvio();
      irA("briefing", "archivo");
    });
  }
  document.getElementById("btnExportarResultado").addEventListener("click", function () {
    descargarBitacora(partida.bitacora);
  });
}

function pintarBitacoraPantalla() {
  const raiz = document.getElementById("pantalla");
  let html = "<section class=\"panel\"><h2>Bitácora</h2><p class=\"historia\">La instancia sale de la partida. La prueba se escribe a mano.</p>";
  todosLosSellos().forEach(function (sello) {
    const hueco = partida.bitacora.sellos[sello.id];
    html +=
      "<div class=\"bitacora-sello\">" +
      "<h3>" + sello.nombre + "</h3>" +
      "<p>Estado: " + (hueco.marcado ? "ganado" : "en espera") +
      ". Instancia: " + (hueco.instancia ? "guardada" : "vacía") + "</p>" +
      "<div class=\"hueco\">Prueba: " + (hueco.prueba ? hueco.prueba : "en blanco") + "</div>" +
      "</div>";
  });
  html += "<div class=\"acciones\"><button type=\"button\" id=\"btnBitacoraVolver\">Volver</button></div></section>";
  raiz.innerHTML = html;
  document.getElementById("btnBitacoraVolver").addEventListener("click", function () {
    irA(partida.nivel ? "niveles" : "portada");
  });
}

function pintar() {
  if (partida.pantalla === "portada") pintarPortada();
  else if (partida.pantalla === "niveles") pintarNiveles();
  else if (partida.pantalla === "briefing") pintarBriefing();
  else if (partida.pantalla === "juego") pintarJuego();
  else if (partida.pantalla === "resultado") pintarResultado();
  else if (partida.pantalla === "bitacora") pintarBitacoraPantalla();
}

document.getElementById("btnNiveles").addEventListener("click", function () { irA("niveles"); });
document.getElementById("btnBitacora").addEventListener("click", function () { irA("bitacora"); });
document.getElementById("btnExportar").addEventListener("click", function () {
  descargarBitacora(partida.bitacora);
});

window.Archivo = {
  partida: partida,
  marcarSello: function (id, instancia) {
    return marcarSello(partida.bitacora, id, instancia);
  }
};

pintar();
