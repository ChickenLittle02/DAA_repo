/* El envío de la noche. Todas las escenas leen estos mismos objetos.
   Los números están elegidos para que las escenas posteriores tengan
   un caso concreto: la mezcla, el atajo que falla, el intercambio,
   un flujo lejos del máximo, la partición y el emparejamiento. */

const ENVIO = {
  archivo: "Archivo General",
  turno: "Guardia nocturna",

  /* Número de registro del envío. 1 000 001 = 101 × 9901.
     En dígitos son 7. En bits son 20. Probar divisores hasta la raíz
     recorre hasta 1000, y eso es exponencial en el tamaño en bits. */
  registro: 1000001,

  /* Dos números de catálogo, para multiplicar partiéndolos en mitades. */
  catalogo: ["4821", "3756"],

  /* Ocho expedientes. Ocho es potencia de 2, así la pila se parte
     en mitades iguales. Los sellos son una permutación de 1 a 8.
     Los grosores suman S = 36. Hay subconjuntos que suman T = 15,
     por ejemplo 5+4+6. */
  expedientes: [
    { id: "E1", nombre: "Acta 1842",   sello: 4, grosor: 3, legajo: "Actas",  registro: 104729 },
    { id: "E2", nombre: "Plano norte", sello: 1, grosor: 5, legajo: "Planos", registro: 130363 },
    { id: "E3", nombre: "Censo 1907",  sello: 7, grosor: 2, legajo: "Censos", registro: 169087 },
    { id: "E4", nombre: "Carta real",  sello: 3, grosor: 4, legajo: "Cartas", registro: 179424 },
    { id: "E5", nombre: "Mapa costa",  sello: 8, grosor: 6, legajo: "Planos", registro: 189947 },
    { id: "E6", nombre: "Acta 1911",   sello: 2, grosor: 1, legajo: "Actas",  registro: 199999 },
    { id: "E7", nombre: "Censo 1919",  sello: 6, grosor: 7, legajo: "Censos", registro: 214759 },
    { id: "E8", nombre: "Plano sur",   sello: 5, grosor: 8, legajo: "Planos", registro: 223607 }
  ],

  /* Una disputa es un par de posiciones i < j con sello mayor en i.
     La tabla anota, para cada expediente, cuántas disputas lo tienen
     como el de la derecha. Empieza vacía: todavía no se mezcló la pila. */
  tablaDisputas: {
    llena: false,
    cuentas: [null, null, null, null, null, null, null, null]
  },

  /* Nueve firmas. Rivas aparece 4 veces, y la mayoría pediría 5.
     Boyer-Moore termina con candidato Rivas y contador 1.
     El atajo que mira solo el candidato final declara ganador a Rivas
     y se equivoca: no hay mayoría. */
  firmas: ["Rivas", "Soto", "Rivas", "Mena", "Rivas", "Soto", "Mena", "Paz", "Rivas"],

  /* Gale-Shapley. Tres solicitantes y tres mesas, con preferencias. */
  estable: {
    solicitantes: [
      { id: "vega", nombre: "Vega", prefiere: ["norte", "centro", "sur"] },
      { id: "ruiz", nombre: "Ruiz", prefiere: ["centro", "norte", "sur"] },
      { id: "sol",  nombre: "Sol",  prefiere: ["norte", "centro", "sur"] }
    ],
    mesas: [
      { id: "norte",  nombre: "Mesa norte",  prefiere: ["ruiz", "vega", "sol"] },
      { id: "centro", nombre: "Mesa centro", prefiere: ["vega", "ruiz", "sol"] },
      { id: "sur",    nombre: "Mesa sur",    prefiere: ["vega", "ruiz", "sol"] }
    ]
  },

  /* Lectores con duración y plazo. El orden de llegada 1, 2, 3, 4
     deja retraso máximo 1: Ruiz termina en 4 y su plazo es 3.
     Ordenar por plazo (Ruiz, Sol, Vega, Paz) deja retraso máximo 0.
     En el orden de llegada, Vega va delante de Ruiz y sus plazos
     están invertidos: 8 > 3. */
  lectores: [
    { id: "vega", nombre: "Vega", duracion: 1, plazo: 8 },
    { id: "ruiz", nombre: "Ruiz", duracion: 3, plazo: 3 },
    { id: "sol",  nombre: "Sol",  duracion: 2, plazo: 6 },
    { id: "paz",  nombre: "Paz",  duracion: 4, plazo: 10 }
  ],

  /* Caché del mostrador: caben 2 expedientes. La secuencia de pedidos
     sirve para Belady, que desaloja lo que se pide más tarde. */
  mostrador: {
    capacidad: 2,
    pedidos: ["E1", "E2", "E3", "E1", "E4", "E2", "E1", "E3"]
  },

  /* Trámites de duración 1, con plazo y penalización. El goloso
     de matroides los ordena por penalización. */
  tramites: [
    { id: "T1", nombre: "Sellar el acta",     plazo: 2, penalizacion: 5 },
    { id: "T2", nombre: "Firmar el censo",    plazo: 1, penalizacion: 8 },
    { id: "T3", nombre: "Guardar el plano",   plazo: 2, penalizacion: 3 },
    { id: "T4", nombre: "Cerrar la notaría",  plazo: 3, penalizacion: 4 },
    { id: "T5", nombre: "Revisar el mapa",    plazo: 1, penalizacion: 2 }
  ],

  /* Plano de seis salas. Es la red de Dinic de la conferencia 13,
     con nombres del archivo. Un camino Vestíbulo–Actas–Censos–Salida
     manda 3 y se queda lejos del máximo, que es 9.
     El corte mínimo deja del lado de la fuente a Vestíbulo, Planos
     y Censos, y corta Actas, Planos–Actas y Censos–Salida. */
  plano: {
    fuente: "vestibulo",
    sumidero: "salida",
    salas: [
      { id: "vestibulo", nombre: "Vestíbulo", x: 90,  y: 200 },
      { id: "actas",     nombre: "Actas",     x: 250, y: 80  },
      { id: "planos",    nombre: "Planos",    x: 250, y: 320 },
      { id: "censos",    nombre: "Censos",    x: 450, y: 320 },
      { id: "deposito",  nombre: "Depósito",  x: 450, y: 80  },
      { id: "salida",    nombre: "Salida",    x: 610, y: 200 }
    ],
    pasillos: [
      { id: "P1", de: "vestibulo", a: "actas",    capacidad: 3, largo: 8 },
      { id: "P2", de: "vestibulo", a: "planos",   capacidad: 9, largo: 8 },
      { id: "P3", de: "planos",    a: "actas",    capacidad: 2, largo: 6 },
      { id: "P4", de: "actas",     a: "censos",   capacidad: 3, largo: 10 },
      { id: "P5", de: "actas",     a: "deposito", capacidad: 9, largo: 6 },
      { id: "P6", de: "planos",    a: "censos",   capacidad: 9, largo: 6 },
      { id: "P7", de: "censos",    a: "salida",   capacidad: 4, largo: 8 },
      { id: "P8", de: "deposito",  a: "salida",   capacidad: 7, largo: 8 }
    ]
  },

  /* Suma de grosores S = 36, meta T = 15.
     La reducción a partición agrega legajos de grosor T+1 = 16
     y S−T+1 = 22. Cada carrito carga S+1 = 37. Esos dos legajos
     juntos pesan 38, así que no caben en el mismo carrito. */
  sumaSubconjuntos: {
    meta: 15,
    suma: 36
  },
  carritos: [
    { id: "izquierdo", nombre: "Carrito izquierdo", capacidad: 37, carga: [] },
    { id: "derecho",   nombre: "Carrito derecho",   capacidad: 37, carga: [] }
  ],
  legajosFalsos: [
    { id: "F1", nombre: "Legajo T+1",     grosor: 16 },
    { id: "F2", nombre: "Legajo S−T+1",   grosor: 22 }
  ],

  /* Frecuencias de consulta del catálogo, para el árbol óptimo. */
  consultasCatalogo: [
    { clave: "Acta",  frecuencia: 4 },
    { clave: "Censo", frecuencia: 2 },
    { clave: "Carta", frecuencia: 1 },
    { clave: "Mapa",  frecuencia: 3 },
    { clave: "Plano", frecuencia: 5 }
  ]
};

function copiaEnvio() {
  return JSON.parse(JSON.stringify(ENVIO));
}

function sumaGrosores(expedientes) {
  return expedientes.reduce(function (s, e) { return s + e.grosor; }, 0);
}
