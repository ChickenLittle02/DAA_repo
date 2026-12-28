/* El sello El ciclo. El jugador elige dónde partir cada tramo,
   qué frente sale en la mezcla y qué número pone en la tabla.
   Un frente mayor o una cuenta falsa no avanzan y cuentan como error. */

function copiaFichas(lista) {
  return lista.map(function (e) {
    return { id: e.id, nombre: e.nombre, sello: e.sello, origen: e.origen };
  });
}

function fichasDelEnvio() {
  return ENVIO.expedientes.map(function (e, i) {
    return { id: e.id, nombre: e.nombre, sello: e.sello, origen: i };
  });
}

function tablaVacia() {
  return ENVIO.expedientes.map(function () { return null; });
}

function htmlFichasCiclo(lista, iluminados, frenteIzq, frenteDer, jugables) {
  if (!lista.length) return "<p class=\"vacia\">vacía</p>";
  let html = "<div class=\"pila\">";
  lista.forEach(function (e, i) {
    let clase = "ficha";
    if (iluminados.indexOf(e.id) !== -1) clase += " iluminada";
    if (e.id === frenteIzq || e.id === frenteDer) clase += " frente";
    if (jugables && (e.id === frenteIzq || e.id === frenteDer)) clase += " jugable";
    html +=
      "<button type=\"button\" class=\"" + clase + "\" data-ficha=\"" + e.id + "\"" +
      (jugables && (e.id === frenteIzq || e.id === frenteDer) ? "" : " disabled") + ">" +
      "<div class=\"id\">puesto " + (e.origen + 1) + "</div>" +
      "<div class=\"nombre\">" + e.nombre + "</div>" +
      "<div class=\"dato\">sello " + e.sello + "</div>" +
      "</button>";
  });
  html += "</div>";
  return html;
}

function htmlFilaPartir(lista) {
  let html = "<div class=\"fila-partir\"><div class=\"fila-fichas\">";
  lista.forEach(function (e, i) {
    html +=
      "<div class=\"col-partir\">" +
      "<div class=\"ficha\">" +
      "<div class=\"id\">puesto " + (e.origen + 1) + "</div>" +
      "<div class=\"nombre\">" + e.nombre + "</div>" +
      "<div class=\"dato\">sello " + e.sello + "</div>" +
      "</div>";
    if (i < lista.length - 1) {
      html += "<button type=\"button\" class=\"corte\" data-corte=\"" + (i + 1) + "\">partir aquí</button>";
    }
    html += "</div>";
  });
  html += "</div></div>";
  return html;
}

function htmlTablaCiclo(tabla, origenActivo) {
  let html = "<table class=\"datos\"><thead><tr><th>puesto en la fila de llegada</th><th>expediente</th><th>sello</th><th>disputas como el de la derecha</th></tr></thead><tbody>";
  ENVIO.expedientes.forEach(function (e, i) {
    const cuenta = tabla[i];
    html += "<tr" + (origenActivo === i ? " class=\"activa\"" : "") + "><td>" + (i + 1) + "</td><td>" + e.nombre + "</td><td>" + e.sello + "</td><td class=\"" +
      (cuenta === null ? "vacia" : "") + "\">" + (cuenta === null ? "—" : cuenta) + "</td></tr>";
  });
  html += "</tbody></table>";
  return html;
}

function htmlCuentas(maximo) {
  let html = "<div class=\"cuentas\"><p class=\"subtitulo\">Elige el número que pones en la tabla</p>";
  for (let n = 0; n <= maximo; n++) {
    html += "<button type=\"button\" class=\"cuenta\" data-cuenta=\"" + n + "\">" + n + "</button>";
  }
  html += "</div>";
  return html;
}

function sellosDe(lista) {
  return "|" + lista.map(function (e) { return e.sello; }).join("|") + "|";
}

function htmlArbolCiclo(ciclo) {
  if (!ciclo.raiz && ciclo.raiz !== 0) return "";
  const nodos = ciclo.nodos;
  const hojas = [];
  function recoger(id) {
    const n = nodos[id];
    if (n.izq === null || n.izq === undefined) {
      hojas.push(id);
      return;
    }
    recoger(n.izq);
    recoger(n.der);
  }
  recoger(ciclo.raiz);

  const anchoHoja = 92;
  const altoNivel = 78;
  const margen = 64;
  const xs = {};
  hojas.forEach(function (id, i) { xs[id] = margen + i * anchoHoja; });

  function colocar(id, nivel) {
    const n = nodos[id];
    n.nivel = nivel;
    if (n.izq === null || n.izq === undefined) return xs[id];
    const a = colocar(n.izq, nivel + 1);
    const b = colocar(n.der, nivel + 1);
    xs[id] = (a + b) / 2;
    return xs[id];
  }
  colocar(ciclo.raiz, 0);

  let profundidad = 0;
  Object.keys(nodos).forEach(function (id) {
    if (nodos[id].nivel > profundidad) profundidad = nodos[id].nivel;
  });

  const width = Math.max(360, margen * 2 + Math.max(hojas.length - 1, 0) * anchoHoja);
  const height = 36 + (profundidad + 1) * altoNivel;
  if (hojas.length === 1) xs[hojas[0]] = width / 2;
  const actual = ciclo.fase === "partir" && ciclo.pendientesPartir.length
    ? ciclo.pendientesPartir[0]
    : (ciclo.mezcla ? ciclo.mezcla.id : null);

  let svg = "<svg class=\"arbol\" viewBox=\"0 0 " + width + " " + height + "\" role=\"img\" aria-label=\"Árbol de cortes de la pila\">";
  Object.keys(nodos).forEach(function (id) {
    const n = nodos[id];
    if (n.izq === null || n.izq === undefined) return;
    const x1 = xs[n.id];
    const y1 = 28 + n.nivel * altoNivel;
    [n.izq, n.der].forEach(function (hijo) {
      const h = nodos[hijo];
      svg += "<line class=\"rama\" x1=\"" + x1 + "\" y1=\"" + y1 + "\" x2=\"" + xs[hijo] + "\" y2=\"" + (28 + h.nivel * altoNivel) + "\"></line>";
    });
  });
  Object.keys(nodos).forEach(function (id) {
    const n = nodos[id];
    const x = xs[n.id];
    const y = 28 + n.nivel * altoNivel;
    const texto = sellosDe(n.items || []);
    const caja = Math.max(48, 16 + texto.length * 7.2);
    const clase = "nodo" + (n.id === actual ? " actual" : "") + (n.listo ? " listo" : "");
    svg += "<g class=\"" + clase + "\">";
    svg += "<rect x=\"" + (x - caja / 2) + "\" y=\"" + (y - 16) + "\" width=\"" + caja + "\" height=\"32\" rx=\"8\"></rect>";
    svg += "<text x=\"" + x + "\" y=\"" + (y + 4) + "\">" + texto + "</text>";
    svg += "</g>";
  });
  svg += "</svg>";
  return svg;
}

function instanciaCiclo(ciclo) {
  return {
    permutacion: ENVIO.expedientes.map(function (e) { return e.sello; }),
    tabla: ciclo.tabla.slice(),
    expedientes: ENVIO.expedientes.map(function (e) {
      return { id: e.id, nombre: e.nombre, sello: e.sello };
    })
  };
}

function reiniciarCiclo() {
  const pila = fichasDelEnvio();
  partida.ciclo = {
    fase: "partir",
    pila: pila,
    tabla: tablaVacia(),
    nodos: {
      0: { id: 0, items: copiaFichas(pila), izq: null, der: null, listo: false, nivel: 0 }
    },
    raiz: 0,
    nNodos: 1,
    pendientesPartir: [0],
    trabajos: [],
    trabajo: 0,
    mezcla: null,
    iluminados: [],
    colaConteo: [],
    pendiente: null,
    huboCritico: false,
    errores: 0,
    aviso: null,
    mensaje: "Tu misión principal es ordenar la pila por sello. Para eso partes la fila y, al mezclar, rellenas la tabla. Elige entre qué dos expedientes partes este tramo."
  };
}

function asegurarCiclo() {
  if (!partida.ciclo) reiniciarCiclo();
}

function nodoActualPartir() {
  const ciclo = partida.ciclo;
  if (!ciclo.pendientesPartir.length) return null;
  return ciclo.nodos[ciclo.pendientesPartir[0]];
}

function armarTrabajosDesdeArbol() {
  const ciclo = partida.ciclo;
  ciclo.trabajos = [];
  function caminar(id) {
    const n = ciclo.nodos[id];
    if (n.izq === null || n.izq === undefined) return;
    caminar(n.izq);
    caminar(n.der);
    ciclo.trabajos.push(id);
  }
  caminar(ciclo.raiz);
  ciclo.trabajo = 0;
}

function partirEn(corte) {
  const ciclo = partida.ciclo;
  if (ciclo.fase !== "partir") return;
  const nodo = nodoActualPartir();
  if (!nodo || corte < 1 || corte >= nodo.items.length) return;

  const izqId = ciclo.nNodos++;
  const derId = ciclo.nNodos++;
  ciclo.nodos[izqId] = {
    id: izqId,
    items: copiaFichas(nodo.items.slice(0, corte)),
    izq: null,
    der: null,
    listo: nodo.items.slice(0, corte).length === 1,
    nivel: 0
  };
  ciclo.nodos[derId] = {
    id: derId,
    items: copiaFichas(nodo.items.slice(corte)),
    izq: null,
    der: null,
    listo: nodo.items.slice(corte).length === 1,
    nivel: 0
  };
  nodo.izq = izqId;
  nodo.der = derId;
  nodo.corte = corte;
  ciclo.pendientesPartir.shift();
  if (!ciclo.nodos[izqId].listo) ciclo.pendientesPartir.push(izqId);
  if (!ciclo.nodos[derId].listo) ciclo.pendientesPartir.push(derId);

  limpiarAviso(ciclo);
  ciclo.mensaje = "Partiste después de " + corte + (corte === 1 ? " expediente" : " expedientes") +
    ". El árbol ya muestra los dos tramos.";

  if (!ciclo.pendientesPartir.length) {
    armarTrabajosDesdeArbol();
    ciclo.mensaje += " Todos los tramos quedaron partidos. Ahora mezclas, para ordenar la fila y llenar la tabla.";
    abrirMezclaActual();
  } else {
    const siguiente = nodoActualPartir();
    ciclo.mensaje += " Ahora partes el tramo de sellos " + sellosDe(siguiente.items) + ".";
  }
}

function abrirMezclaActual() {
  const ciclo = partida.ciclo;
  if (ciclo.trabajo >= ciclo.trabajos.length) {
    empezarCierreTabla();
    return;
  }
  const id = ciclo.trabajos[ciclo.trabajo];
  const nodo = ciclo.nodos[id];
  const L = copiaFichas(ciclo.nodos[nodo.izq].items);
  const R = copiaFichas(ciclo.nodos[nodo.der].items);
  ciclo.fase = "mezclar";
  ciclo.mezcla = { id: id, L: L, R: R, i: 0, j: 0, salida: [] };
  ciclo.iluminados = [];
  ciclo.pendiente = null;
  ciclo.mensaje = "Hay dos tramos ordenados. El de la izquierda y el de la derecha se mezclan en una sola fila. Elige el frente de sello menor.";
}

function valorActual(origen) {
  const cuenta = partida.ciclo.tabla[origen];
  return cuenta === null ? 0 : cuenta;
}

function pedirConteo(ficha, k, iluminados) {
  const ciclo = partida.ciclo;
  ciclo.colaConteo.push({
    origen: ficha.origen,
    ficha: ficha,
    k: k,
    iluminados: iluminados.slice(),
    esperado: valorActual(ficha.origen) + k
  });
}

function abrirSiguienteConteo() {
  const ciclo = partida.ciclo;
  if (!ciclo.colaConteo.length) return false;
  ciclo.pendiente = ciclo.colaConteo.shift();
  ciclo.fase = "contar";
  ciclo.iluminados = ciclo.pendiente.iluminados;
  const ficha = ciclo.pendiente.ficha;
  const k = ciclo.pendiente.k;
  if (k > 0) {
    ciclo.mensaje = "Salió " + ficha.nombre + " del tramo derecho. En el tramo izquierdo " +
      (k === 1 ? "queda 1 expediente iluminado: está más a la izquierda en este tramo y tiene sello mayor."
        : "quedan " + k + " expedientes iluminados: están más a la izquierda en este tramo y tienen sello mayor.") +
      " Elige cuántas disputas pones ahora en su casilla.";
  } else {
    ciclo.mensaje = "Salió " + ficha.nombre + " del tramo derecho. En el tramo izquierdo ya no queda nadie, así que esta salida no suma disputas nuevas. Elige el número que queda en su casilla.";
  }
  return true;
}

function vaciarSiHaceFalta() {
  const ciclo = partida.ciclo;
  const m = ciclo.mezcla;
  if (!m) return;
  while (m.i >= m.L.length && m.j < m.R.length) {
    const ficha = m.R[m.j];
    pedirConteo(ficha, 0, []);
    m.salida.push(ficha);
    m.j += 1;
  }
  while (m.j >= m.R.length && m.i < m.L.length) {
    m.salida.push(m.L[m.i]);
    m.i += 1;
  }
  if (abrirSiguienteConteo()) return;
  if (m.i >= m.L.length && m.j >= m.R.length) {
    ciclo.nodos[m.id].items = copiaFichas(m.salida);
    ciclo.nodos[m.id].listo = true;
    ciclo.fase = "entre";
    ciclo.mensaje = (ciclo.mensaje ? ciclo.mensaje + " " : "") +
      "Esta mezcla cerró con sellos " + m.salida.map(function (e) { return e.sello; }).join(", ") + ".";
  }
}

function continuarCiclo() {
  const ciclo = partida.ciclo;
  if (ciclo.fase !== "entre") return;
  ciclo.trabajo += 1;
  ciclo.mezcla = null;
  ciclo.iluminados = [];
  abrirMezclaActual();
}

function empezarCierreTabla() {
  const ciclo = partida.ciclo;
  ciclo.pila = copiaFichas(ciclo.nodos[ciclo.raiz].items);
  ciclo.colaConteo = [];
  ciclo.tabla.forEach(function (cuenta, origen) {
    if (cuenta === null) {
      const ficha = ciclo.pila.filter(function (e) { return e.origen === origen; })[0] ||
        fichasDelEnvio()[origen];
      ciclo.colaConteo.push({
        origen: origen,
        ficha: ficha,
        k: 0,
        iluminados: [],
        esperado: 0,
        cierre: true
      });
    }
  });
  if (abrirSiguienteConteo()) {
    ciclo.mensaje = "La fila ya está ordenada. Quedan casillas vacías: esos expedientes no tuvieron disputas como el de la derecha. Elige el número que pones en la casilla de " +
      ciclo.pendiente.ficha.nombre + ".";
    return;
  }
  ciclo.fase = "fin";
  ciclo.mensaje = "La pila quedó ordenada y la tabla está llena. La noche puede cerrarse.";
}

function fallarCiclo(porque, queHacer) {
  const ciclo = partida.ciclo;
  anotarError(ciclo, porque, queHacer);
}

function elegirFrente(id) {
  const ciclo = partida.ciclo;
  if (ciclo.fase !== "mezclar" || !ciclo.mezcla) return;
  const m = ciclo.mezcla;
  const izq = m.i < m.L.length ? m.L[m.i] : null;
  const der = m.j < m.R.length ? m.R[m.j] : null;
  if (!izq || !der) return;

  const eligioIzq = izq.id === id;
  const eligioDer = der.id === id;
  if (!eligioIzq && !eligioDer) return;

  const debeSalirIzq = izq.sello <= der.sello;
  if (eligioIzq && !debeSalirIzq) {
    fallarCiclo(
      "Sacaste " + izq.nombre + ", sello " + izq.sello + ", y en el otro frente estaba " + der.nombre + ", sello " + der.sello + ". El sello mayor no puede salir primero, porque la fila dejaría de ordenarse.",
      "Saca " + der.nombre + ", que tiene el sello menor, " + der.sello + "."
    );
    return;
  }
  if (eligioDer && debeSalirIzq) {
    fallarCiclo(
      "Sacaste " + der.nombre + ", sello " + der.sello + ", y en el otro frente estaba " + izq.nombre + ", sello " + izq.sello + ". El sello mayor no puede salir primero, porque la fila dejaría de ordenarse.",
      "Saca " + izq.nombre + ", que tiene el sello menor, " + izq.sello + "."
    );
    return;
  }

  limpiarAviso(ciclo);
  if (eligioIzq) {
    m.salida.push(izq);
    m.i += 1;
    ciclo.iluminados = [];
    ciclo.mensaje = "Salió " + izq.nombre + " del tramo izquierdo. En esta mezcla no suma disputas nuevas.";
    vaciarSiHaceFalta();
  } else {
    const k = m.L.length - m.i;
    const iluminados = m.L.slice(m.i).map(function (e) { return e.id; });
    pedirConteo(der, k, iluminados);
    m.salida.push(der);
    m.j += 1;
    if (k > 0) ciclo.huboCritico = true;
    abrirSiguienteConteo();
  }
}

function elegirCuenta(valor) {
  const ciclo = partida.ciclo;
  if (ciclo.fase !== "contar" || !ciclo.pendiente) return;
  const pendiente = ciclo.pendiente;
  if (valor !== pendiente.esperado) {
    const k = pendiente.k;
    const queHacer = pendiente.cierre
      ? "Pon 0: ese expediente no tuvo disputas como el de más a la derecha."
      : (k > 0
        ? "Cuenta los expedientes iluminados del tramo izquierdo y suma ese número a lo que ya había en la casilla. El número correcto ahora es " + pendiente.esperado + "."
        : "En el tramo izquierdo ya no queda nadie, así que la casilla se queda en " + pendiente.esperado + ".");
    fallarCiclo(
      "Pusiste " + valor + " en la casilla de " + pendiente.ficha.nombre + ". Ese número no cuenta bien las disputas de este paso.",
      queHacer
    );
    return;
  }
  limpiarAviso(ciclo);
  ciclo.tabla[pendiente.origen] = valor;
  ciclo.pendiente = null;
  ciclo.mensaje = "En la casilla de " + pendiente.ficha.nombre + " quedó " + valor + ".";
  if (abrirSiguienteConteo()) return;
  if (ciclo.mezcla) {
    ciclo.fase = "mezclar";
    vaciarSiHaceFalta();
    return;
  }
  empezarCierreTabla();
}

function aplicarCierreCiclo() {
  const ciclo = partida.ciclo;
  if (ciclo.fase !== "fin" || !ciclo.huboCritico) return;
  ENVIO.tablaDisputas.llena = true;
  ENVIO.tablaDisputas.cuentas = ciclo.tabla.slice();
  partida.bitacora.envio.tablaDisputas.llena = true;
  partida.bitacora.envio.tablaDisputas.cuentas = ciclo.tabla.slice();
  marcarSello(partida.bitacora, "ciclo", instanciaCiclo(ciclo));
}

function cerrarCicloConResultado() {
  const ciclo = partida.ciclo;
  if (ciclo.fase === "fin") aplicarCierreCiclo();
  const gano = ciclo.fase === "fin" && ciclo.huboCritico && partida.bitacora.sellos.ciclo.marcado;
  const perdio = ciclo.fase === "derrota";
  partida.resultado = {
    nivel: "ciclo",
    terminada: gano || perdio,
    gano: gano,
    perdio: perdio,
    titulo: gano ? "Ganaste el sello El ciclo" : (perdio ? "Perdiste la noche" : "Saliste antes de terminar"),
    detalle: gano
      ? "Partiste la fila, mezclaste sin sacar un frente mayor y pusiste en la tabla las disputas de cada expediente. La bitácora guardó la permutación y la tabla. La prueba sigue en blanco, para escribirla a mano."
      : (perdio
        ? ciclo.motivo + " El sello sigue en espera. Tienes que volver a empezar la partida."
        : "El sello sigue en espera. Para ganarlo tienes que partir, mezclar bien, contar las disputas y llenar la tabla.")
  };
  irA("resultado");
}

function objetivoCiclo(ciclo) {
  if (ciclo.fase === "partir") return "Elige en qué punto partes este tramo. El árbol muestra cada corte.";
  if (ciclo.fase === "contar") return "Elige el número de disputas que pones en la tabla.";
  if (ciclo.fase === "mezclar") return "Elige el frente de sello menor. Mezclar ordena la fila y deja ver las disputas.";
  if (ciclo.fase === "entre") return "Esta mezcla ya cerró. Sigue con la siguiente.";
  return "La noche de El ciclo se cierra cuando la fila queda ordenada y la tabla llena.";
}

function pintarCiclo() {
  asegurarCiclo();
  const ciclo = partida.ciclo;
  const raiz = document.getElementById("pantalla");
  const mezcla = ciclo.mezcla;
  const frenteIzq = mezcla && mezcla.i < mezcla.L.length ? mezcla.L[mezcla.i].id : null;
  const frenteDer = mezcla && mezcla.j < mezcla.R.length ? mezcla.R[mezcla.j].id : null;
  const jugables = ciclo.fase === "mezclar" && frenteIzq && frenteDer;
  const origenActivo = ciclo.pendiente ? ciclo.pendiente.origen : null;

  raiz.innerHTML = "";
  const caja = document.createElement("section");
  caja.className = "panel";
  caja.innerHTML =
    "<p class=\"sello-noche\">Noche 1. Fundamentos</p>" +
    "<h2>El ciclo</h2>" +
    "<p class=\"objetivo\">" + objetivoCiclo(ciclo) + "</p>" +
    htmlMarcadorErrores(ciclo) +
    htmlAvisoError(ciclo) +
    "<p class=\"historia\">" + ciclo.mensaje + "</p>";

  const escena = document.createElement("div");
  escena.id = "escena";
  if (ciclo.fase === "partir") {
    const tramo = nodoActualPartir();
    escena.innerHTML = "<h3 class=\"subtitulo\">Tramo que partes ahora</h3>" +
      (tramo ? htmlFilaPartir(tramo.items) : "") +
      "<h3 class=\"subtitulo\">Árbol de cortes</h3>" + htmlArbolCiclo(ciclo);
  } else if ((ciclo.fase === "mezclar" || ciclo.fase === "contar" || (ciclo.fase === "derrota" && mezcla)) && mezcla) {
    escena.innerHTML =
      "<h3 class=\"subtitulo\">Tramo izquierdo</h3>" + htmlFichasCiclo(mezcla.L.slice(mezcla.i), ciclo.iluminados, frenteIzq, frenteDer, jugables) +
      "<h3 class=\"subtitulo\">Tramo derecho</h3>" + htmlFichasCiclo(mezcla.R.slice(mezcla.j), [], frenteIzq, frenteDer, jugables) +
      "<h3 class=\"subtitulo\">Mezcla</h3>" + htmlFichasCiclo(mezcla.salida, [], null, null, false) +
      "<h3 class=\"subtitulo\">Árbol de cortes</h3>" + htmlArbolCiclo(ciclo);
    if (ciclo.fase === "contar") escena.innerHTML += htmlCuentas(7);
  } else if (ciclo.fase === "entre" && mezcla) {
    escena.innerHTML =
      "<h3 class=\"subtitulo\">Mezcla cerrada</h3>" + htmlFichasCiclo(mezcla.salida, ciclo.iluminados, null, null, false) +
      "<h3 class=\"subtitulo\">Árbol de cortes</h3>" + htmlArbolCiclo(ciclo);
  } else if (ciclo.fase === "contar") {
    escena.innerHTML =
      "<h3 class=\"subtitulo\">Pila ordenada</h3>" + htmlFichasCiclo(ciclo.pila, [], null, null, false) +
      "<h3 class=\"subtitulo\">Árbol de cortes</h3>" + htmlArbolCiclo(ciclo) +
      htmlCuentas(7);
  } else {
    escena.innerHTML = "<h3 class=\"subtitulo\">Pila</h3>" + htmlFichasCiclo(ciclo.pila, ciclo.iluminados, null, null, false) +
      "<h3 class=\"subtitulo\">Árbol de cortes</h3>" + htmlArbolCiclo(ciclo);
  }
  escena.innerHTML += "<h3 class=\"subtitulo\">Tabla de disputas</h3>" + htmlTablaCiclo(ciclo.tabla, origenActivo);
  caja.appendChild(escena);

  const barra = document.createElement("div");
  barra.className = "acciones escena-acciones";
  if (ciclo.fase === "entre") {
    barra.innerHTML = "<button type=\"button\" class=\"principal\" id=\"btnCicloSeguir\">Seguir con la mezcla</button>";
  } else if (ciclo.fase === "fin" || ciclo.fase === "derrota") {
    barra.innerHTML = "<button type=\"button\" class=\"principal\" id=\"btnCicloCerrar\">Ver resultado</button>";
  }
  barra.innerHTML +=
    "<button type=\"button\" id=\"btnCicloReinicio\">Volver a empezar</button>" +
    "<button type=\"button\" id=\"btnCicloVolver\">Salir del nivel</button>";
  caja.appendChild(barra);
  raiz.appendChild(caja);

  const seguir = document.getElementById("btnCicloSeguir");
  if (seguir) {
    seguir.addEventListener("click", function () {
      continuarCiclo();
      pintar();
    });
  }
  const cerrar = document.getElementById("btnCicloCerrar");
  if (cerrar) {
    cerrar.addEventListener("click", function () {
      cerrarCicloConResultado();
    });
  }
  document.getElementById("btnCicloReinicio").addEventListener("click", function () {
    reiniciarCiclo();
    pintar();
  });
  document.getElementById("btnCicloVolver").addEventListener("click", function () {
    cerrarCicloConResultado();
  });
  escena.querySelectorAll("[data-ficha]").forEach(function (boton) {
    boton.addEventListener("click", function () {
      elegirFrente(boton.getAttribute("data-ficha"));
      pintar();
    });
  });
  escena.querySelectorAll("[data-corte]").forEach(function (boton) {
    boton.addEventListener("click", function () {
      partirEn(Number(boton.getAttribute("data-corte")));
      pintar();
    });
  });
  escena.querySelectorAll("[data-cuenta]").forEach(function (boton) {
    boton.addEventListener("click", function () {
      elegirCuenta(Number(boton.getAttribute("data-cuenta")));
      pintar();
    });
  });
}

function abrirCiclo() {
  partida.nivel = "ciclo";
  partida.pantalla = "juego";
  asegurarCiclo();
  pintar();
}
