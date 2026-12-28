/* Cada sello es un nivel. La presentación es un relato en párrafos:
   la noche, el problema y lo que el jugador puede hacer. */

const NIVELES = {
  archivo: {
    id: "archivo",
    nombre: "Conocer el envío",
    noche: "Antes de las noches",
    jugable: true,
    sello: false,
    historia: [
      "Cierras la puerta del archivo y el mostrador ya está ocupado. Hay expedientes atados, una fila de firmas, lectores que miran el reloj, un plano con pasillos estrechos y dos carritos vacíos. Nadie te pide todavía que resuelvas nada. Primero hay que reconocer las piezas, porque las tres noches van a hablar de estas mismas cosas con otras palabras.",
      "Cuando termines de mirar, el archivero de la guardia anterior te deja tres encargos sobre la mesa. Uno se resuelve comparando sellos. Otro, cargando grosores. Otro, midiendo pasillos. Si pones cada encargo en la pieza que le toca, el recorrido queda cerrado. Si los cruzas, la noche empieza torcida y puedes volver a intentarlo."
    ]
  },
  ciclo: {
    id: "ciclo",
    nombre: "El ciclo",
    noche: "Noche 1. Fundamentos",
    jugable: true,
    sello: true,
    historia: [
      "Eres el archivista de la guardia nocturna. Cuando cierras el archivo, el depósito te entrega una pila de ocho expedientes: actas, planos, censos y una carta. Cada uno trae un sello, un número para compararlo con los demás. El depósito los sacó de las salas en el orden en que estaban guardados, así que la pila llega desordenada: el sello 4 puede ir delante del sello 1.",
      "Tu misión principal es ordenar esa pila por sello, del menor al mayor. Para cumplirla haces otras dos cosas: partes la fila en tramos, y rellenas la tabla de disputas mientras mezclas. Dejas los expedientes en fila sobre la mesa, de izquierda a derecha, en el orden de llegada. El primero queda a la izquierda; el último, a la derecha. Aquí izquierda y derecha son puestos en esa fila.",
      "Una disputa es un par de expedientes de esa fila en el que el de más a la izquierda tiene un sello mayor que el de más a la derecha. El Acta 1842, con sello 4, queda en el primer puesto. El Plano norte, con sello 1, queda en el segundo. El 4 está más a la izquierda y es mayor que el 1, así que esos dos están en disputa. El libro de la noche pide, para cada expediente, cuántas disputas lo tienen a él como el de más a la derecha. Esa tabla está vacía y parte de tu misión es rellenarla.",
      "Mezclar sirve para ordenar: junta dos tramos ya ordenados en una sola fila ordenada por sello. Mientras mezclas, si cada tramo ya está ordenado, las disputas de un expediente del tramo derecho son exactamente los expedientes que todavía quedan en el tramo izquierdo. Tú eliges en qué punto partes, y el árbol muestra cada corte. En cada mezcla eliges qué frente sale: tiene que salir el de sello menor. Cuando sale uno del tramo derecho, eliges qué número pones en su casilla.",
      "Ganas si ordenas la fila, partes, mezclas y rellenas la tabla. Un error no te deja avanzar. Tienes cinco errores en la partida. Al quinto pierdes y tienes que empezar de nuevo. Entonces la bitácora guarda la permutación y la tabla. La prueba de esa noche la escribes tú, a mano."
    ]
  },
  modelo: {
    id: "modelo",
    nombre: "Modelo",
    noche: "Noche 1. Fundamentos",
    jugable: false,
    sello: true,
    historia: [
      "El registro del envío cabe en una línea del libro: 1000001. Parece un dato chico. El problema empieza cuando alguien propone probar divisores hasta la raíz, como si el número fuera una sola ficha y no una tira de bits.",
      "Cuando esta sala se abra, vas a elegir cómo medir la entrada. Si cuentas dígitos o cuentas bits, el mismo procedimiento cambia de tamaño. Una mala medida deja la noche corta de más, o larga sin motivo."
    ]
  },
  informacion: {
    id: "informacion",
    nombre: "Información y adversario",
    noche: "Noche 1. Fundamentos",
    jugable: false,
    sello: true,
    historia: [
      "Hay que coronar el sello más alto y, después, el segundo. El máximo se ve en un torneo: el que pierde sale, el que gana sigue. El segundo es más terco, porque solo pudo perder contra el campeón.",
      "Cuando la sala se abra, vas a armar esos partidos. Dejar fuera a un rival del máximo te puede dar un segundo falso, y la noche se cae."
    ]
  },
  correctitud: {
    id: "correctitud",
    nombre: "Correctitud",
    noche: "Noche 1. Fundamentos",
    jugable: false,
    sello: true,
    historia: [
      "Nueve firmas esperan en el escritorio. Un atajo mira el candidato final y declara ganador. En esta guardia ese atajo miente: nadie firmó más de la mitad.",
      "Cuando la sala se abra, vas a mover el contador firma a firma y a decidir si el candidato sobrevive. Creerle al atajo pierde el sello. Seguir el invariante lo salva."
    ]
  },
  amortizado: {
    id: "amortizado",
    nombre: "Amortizado",
    noche: "Noche 1. Fundamentos",
    jugable: false,
    sello: true,
    historia: [
      "La ventanilla es una cola hecha con dos pilas. Casi siempre un expediente entra o sale sin ruido. De vez en cuando hay que mudar la fila entera, y esa mudanza parece un desastre.",
      "Cuando la sala se abra, vas a decidir cuándo mudar. Si mides solo el peor gesto, la noche parece cara. Si miras la secuencia completa, el costo se reparte."
    ]
  },
  divide: {
    id: "divide",
    nombre: "Divide y vencerás",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "Dos números de catálogo hay que multiplicarlos, y un expediente mediano hay que hallarlo sin ordenar toda la pila. Partir parece fácil. El riesgo está en partir mal y volver a pagar el trabajo entero.",
      "Cuando la sala se abra, vas a elegir los cortes. Un corte que deja casi todo de un lado no baja el costo, y la noche se alarga hasta perderse."
    ]
  },
  fft: {
    id: "fft",
    nombre: "Otra representación",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "Quieres saber cuántos pares de sellos suman cada código. Comparar todos contra todos funciona y cansa. El archivo guarda otra forma de mirar la misma lista: como coeficientes de un polinomio.",
      "Cuando la sala se abra, vas a elegir si te quedas en los pares o cambias de representación. El cambio correcto deja el conteo servido."
    ]
  },
  lasvegas: {
    id: "lasvegas",
    nombre: "Las Vegas",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "Otra vez la pila, ahora con un pivote. Si siempre tomas el primero y el envío llegó ordenado, el trabajo se hunde. El azar no promete una noche corta siempre, pero no se deja engañar por el orden de llegada.",
      "Cuando la sala se abra, vas a elegir pivote fijo o pivote al azar. La elección cambia si la partida se atasca."
    ]
  },
  goloso: {
    id: "goloso",
    nombre: "Goloso",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "Cuatro lectores esperan. Ruiz tiene el plazo más corto y, en el orden de llegada, no va primero. Si dejas ese orden, alguien se pasa del plazo más de la cuenta.",
      "Cuando la sala se abra, vas a proponer el orden de atención. Un orden con plazos invertidos se puede corregir cambiando dos vecinos. Dejar la inversión pierde la noche."
    ]
  },
  matroide: {
    id: "matroide",
    nombre: "Matroide",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "Los trámites duran una hora cada uno, tienen plazo y, si se caen, dejan penalización. Tomar siempre el más caro funciona en esta mesa. En otra mesa, con solapes, la misma costumbre falla.",
      "Cuando la sala se abra, vas a elegir qué trámite entra. El sello pide ver el caso bueno y el contraejemplo."
    ]
  },
  dp: {
    id: "dp",
    nombre: "Programación dinámica",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "En el árbol de estanterías no puedes tomar una caja y también a su padre. Más tarde, con pocas salas, el vigilante tiene que recorrerlas. Probar todas las combinaciones se vuelve una noche infinita.",
      "Cuando la sala se abra, vas a decidir qué recordar en cada estantería. Un estado pobre olvida la frontera y la cuenta sale mal."
    ]
  },
  dpopt: {
    id: "dpopt",
    nombre: "Optimizar la dinámica",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "El catálogo se consulta con frecuencias distintas, y dos copias del mismo legajo llegaron dañadas. La cuenta correcta ya existe. El problema es que, hecha de la forma lenta, no cabe en la guardia.",
      "Cuando la sala se abra, vas a elegir por dónde buscar la raíz y qué fila guardar del alineamiento. La elección baja el trabajo sin cambiar la respuesta."
    ]
  },
  flujo: {
    id: "flujo",
    nombre: "Flujo",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "El envío tiene que cruzar el archivo del vestíbulo a la salida. Cada pasillo aguanta un tope. Un primer camino manda poco y se queda lejos de lo que el plano permite.",
      "Cuando la sala se abra, vas a elegir por dónde empujar. Si no puedes deshacer un envío mal mandado, la noche se atasca. Al final, el corte tiene que contar lo mismo que el flujo."
    ]
  },
  montecarlo: {
    id: "montecarlo",
    nombre: "Monte Carlo",
    noche: "Noche 2. Estrategias",
    jugable: false,
    sello: true,
    historia: [
      "Hay un producto de índices que conviene comprobar sin rehacerlo entero, y un corte de pasillos que se puede buscar al azar. El azar puede fallar. La guardia acepta el riesgo solo si sabes cuánto es y si tiras monedas nuevas al repetir.",
      "Cuando la sala se abra, vas a decidir si reutilizas la misma moneda o cambias. Repetir la misma tirada no baja el error, y la noche puede quedar mal cerrada."
    ]
  },
  pnp: {
    id: "pnp",
    nombre: "P y NP",
    noche: "Noche 3. Intratabilidad",
    jugable: false,
    sello: true,
    historia: [
      "Alguien deja un reparto sobre la mesa y dice que cierra. Encontrarlo pudo costar la noche. Comprobarlo es sumar. El archivo distingue esas dos faenas.",
      "Cuando la sala se abra, vas a decidir si buscas el reparto o verificas el que te dieron. Confundir las dos cosas deja el sello sin marcar."
    ]
  },
  cook: {
    id: "cook",
    nombre: "El primer completo",
    noche: "Noche 3. Intratabilidad",
    jugable: false,
    sello: true,
    historia: [
      "Una máquina de pocos pasos deja una tabla de configuraciones. Cada ventana de esa tabla se puede escribir como una cláusula. Si la tabla acepta, la fórmula se deja satisfacer, y al revés.",
      "Cuando la sala se abra, vas a llenar la tabla y a partir una cláusula larga. Un hueco mal puesto rompe las dos direcciones."
    ]
  },
  grafos: {
    id: "grafos",
    nombre: "Grafos",
    noche: "Noche 3. Intratabilidad",
    jugable: false,
    sello: true,
    historia: [
      "Cada cargo tiene tres versiones, y hay que elegir una sin llevarse dos incompatibles. Esa misma noche se puede contar como un grupo de salas, como un cubrimiento o como tres tintas.",
      "Cuando la sala se abra, vas a elegir la versión de cada cargo. Una pareja incompatible pierde el sello."
    ]
  },
  numeros: {
    id: "numeros",
    nombre: "Números y recorridos",
    noche: "Noche 3. Intratabilidad",
    jugable: false,
    sello: true,
    historia: [
      "Los grosores suman 36 y alguien pregunta por una meta de 15. Entran dos legajos que no estaban en el envío, de 16 y de 22. Juntos no caben en un carrito de 37.",
      "Cuando la sala se abra, vas a repartir. Si pones esos dos legajos juntos, el carrito se pasa y la noche se pierde. Separados, uno de los carritos completa exactamente la meta."
    ]
  },
  exacto: {
    id: "exacto",
    nombre: "Exacto",
    noche: "Noche 3. Intratabilidad",
    jugable: false,
    sello: true,
    historia: [
      "Quieres la mochila óptima, no una que se le parezca. Probarlo todo cabe en una mesa chica y no en esta. La cota fraccionaria dice cuándo una rama ya no puede ganar.",
      "Cuando la sala se abra, vas a decidir si sigues una rama o la cortas. Cortar de más tira el óptimo. No cortar nunca alarga la noche sin necesidad."
    ]
  },
  aproximacion: {
    id: "aproximacion",
    nombre: "Aproximación",
    noche: "Noche 3. Intratabilidad",
    jugable: false,
    sello: true,
    historia: [
      "Las disputas forman un grafo. Cubrirlas todas con el menor número de expedientes es caro. Un atajo toma un emparejamiento y mete los dos extremos de cada arista.",
      "Cuando la sala se abra, vas a elegir aristas que no se toquen. Si dejas una disputa sin cubrir, el sello no cierra. El tamaño del emparejamiento es la vara con la que se mide la razón."
    ]
  },
  tsp: {
    id: "tsp",
    nombre: "TSP y redondeo",
    noche: "Noche 3. Intratabilidad",
    jugable: false,
    sello: true,
    historia: [
      "El vigilante tiene que pasar por cada sala y volver, por los pasillos del plano. El árbol más corto de esas salas no es todavía la ronda, pero dice cuánto puede costar como mínimo.",
      "Cuando la sala se abra, vas a armar esa ronda. Un atajo que ignore el plano puede inflar una distancia y romper cualquier garantía."
    ]
  },
  esquemas: {
    id: "esquemas",
    nombre: "Esquemas",
    noche: "Noche 3. Intratabilidad",
    jugable: false,
    sello: true,
    historia: [
      "Los valores de la mochila se pueden redondear para quedar cerca del óptimo, con un trabajo que crece cuando pides más precisión. Los carritos de la misma carga cuentan otra historia: ahí los números chicos siguen siendo difíciles.",
      "Cuando la sala se abra, vas a elegir cuánto redondear. Pedir precisión de más dispara el tiempo. Creer que el mismo truco sirve para los carritos pierde el contraste de la noche."
    ]
  }
};

function nivelPorId(id) {
  return NIVELES[id] || null;
}

function estadoNivel(id) {
  if (id === "archivo") return "recorrido";
  const hueco = partida.bitacora.sellos[id];
  if (hueco && hueco.marcado) return "ganado";
  const nivel = nivelPorId(id);
  if (nivel && nivel.jugable) return "abierto";
  return "cerrado";
}

function textoEstado(id) {
  const estado = estadoNivel(id);
  if (estado === "ganado") return "ganado";
  if (estado === "abierto") return "jugar";
  if (estado === "recorrido") return "mirar";
  return "pronto";
}

function htmlHistoria(parrafos) {
  return parrafos.map(function (p) {
    return "<p class=\"historia\">" + p + "</p>";
  }).join("");
}
