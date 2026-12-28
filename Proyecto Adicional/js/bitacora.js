/* La bitácora guarda, por cada sello, la instancia que salió en la
   partida y un hueco para la prueba. La prueba se escribe a mano:
   el sitio deja el texto en blanco y no lo genera. */

function bitacoraVacia() {
  const sellos = {};
  todosLosSellos().forEach(function (sello) {
    sellos[sello.id] = {
      id: sello.id,
      nombre: sello.nombre,
      noche: sello.nocheNombre,
      marcado: false,
      instancia: null,
      prueba: ""
    };
  });
  return {
    archivo: ENVIO.archivo,
    turno: ENVIO.turno,
    paso: 0,
    envio: copiaEnvio(),
    sellos: sellos
  };
}

function marcarSello(bitacora, id, instancia) {
  const hueco = bitacora.sellos[id];
  if (!hueco) return false;
  hueco.marcado = true;
  hueco.instancia = instancia;
  return true;
}

function textoInstancia(instancia) {
  if (instancia === null || instancia === undefined) return "(todavía no hay instancia)";
  if (typeof instancia === "string") return instancia;
  return JSON.stringify(instancia, null, 2);
}

function exportarBitacora(bitacora) {
  const lineas = [];
  lineas.push("# Bitácora. Turno de noche en el Archivo General");
  lineas.push("");
  lineas.push("La instancia de cada sello sale de la partida. La prueba se escribe a mano.");
  lineas.push("");
  lineas.push("## Envío");
  lineas.push("");
  lineas.push("- Registro: " + bitacora.envio.registro);
  lineas.push("- Expedientes: " + bitacora.envio.expedientes.length);
  bitacora.envio.expedientes.forEach(function (e) {
    lineas.push("  - " + e.id + " " + e.nombre + ", sello " + e.sello + ", grosor " + e.grosor + ", legajo " + e.legajo);
  });
  lineas.push("- Tabla de disputas: " + (bitacora.envio.tablaDisputas.llena ? "llena" : "vacía"));
  if (bitacora.envio.tablaDisputas.llena) {
    lineas.push("  - cuentas: " + bitacora.envio.tablaDisputas.cuentas.join(", "));
  }
  lineas.push("- Firmas: " + bitacora.envio.firmas.join(", "));
  lineas.push("- Lectores:");
  bitacora.envio.lectores.forEach(function (l) {
    lineas.push("  - " + l.nombre + ", duración " + l.duracion + ", plazo " + l.plazo);
  });
  lineas.push("- Pasillos:");
  bitacora.envio.plano.pasillos.forEach(function (p) {
    lineas.push("  - " + p.de + " → " + p.a + ", capacidad " + p.capacidad);
  });
  lineas.push("- Carritos de capacidad " + bitacora.envio.carritos[0].capacidad);
  lineas.push("- Meta de la suma de subconjuntos: T = " + bitacora.envio.sumaSubconjuntos.meta + ", S = " + bitacora.envio.sumaSubconjuntos.suma);
  lineas.push("");

  todosLosSellos().forEach(function (sello) {
    const hueco = bitacora.sellos[sello.id];
    lineas.push("## " + sello.nombre);
    lineas.push("");
    lineas.push("- Noche: " + sello.nocheNombre);
    lineas.push("- Capítulo: " + sello.capitulo);
    lineas.push("- Marcado: " + (hueco.marcado ? "sí" : "no"));
    lineas.push("- Instancia:");
    lineas.push("");
    lineas.push("```");
    lineas.push(textoInstancia(hueco.instancia));
    lineas.push("```");
    lineas.push("");
    lineas.push("- Prueba:");
    lineas.push("");
    lineas.push(hueco.prueba ? hueco.prueba : "");
    if (sello.id === "ciclo") {
      lineas.push("");
      lineas.push("Huecos para escribir a mano:");
      lineas.push("- Invariante de la mezcla:");
      lineas.push("- Recurrencia T(n) = 2T(n/2) + O(n):");
      lineas.push("- Cota ⌈log₂ n!⌉:");
    }
    lineas.push("");
  });

  return lineas.join("\n");
}

function descargarBitacora(bitacora) {
  const texto = exportarBitacora(bitacora);
  const blob = new Blob([texto], { type: "text/markdown;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "bitacora-turno-de-noche.md";
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}
