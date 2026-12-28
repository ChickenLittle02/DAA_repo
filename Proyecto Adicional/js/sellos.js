/* Los sellos de las tres noches. Un sello se marca solo cuando una
   escena avisa que ocurrió su paso crítico. El cascarón todavía no
   corre ninguna escena, así que hoy todos quedan sin marcar. */

const NOCHES = [
  {
    id: "fundamentos",
    nombre: "Noche 1. Fundamentos",
    sellos: [
      { id: "modelo",       nombre: "Modelo",                    prioridad: false, capitulo: "01. Eficiencia" },
      { id: "ciclo",        nombre: "El ciclo",                  prioridad: true,  capitulo: "02. Oficio y 05. Cotas" },
      { id: "informacion",  nombre: "Información y adversario",  prioridad: false, capitulo: "05. Cotas mínimas" },
      { id: "correctitud",  nombre: "Correctitud",               prioridad: true,  capitulo: "03. Correctitud" },
      { id: "amortizado",   nombre: "Amortizado",                prioridad: false, capitulo: "04. Análisis amortizado" }
    ]
  },
  {
    id: "estrategias",
    nombre: "Noche 2. Estrategias",
    sellos: [
      { id: "divide",       nombre: "Divide y vencerás",         prioridad: false, capitulo: "06. Divide y vencerás" },
      { id: "fft",          nombre: "Otra representación",       prioridad: false, capitulo: "07. FFT" },
      { id: "lasvegas",     nombre: "Las Vegas",                 prioridad: false, capitulo: "08. Las Vegas" },
      { id: "goloso",       nombre: "Goloso",                    prioridad: true,  capitulo: "09. Golosos" },
      { id: "matroide",     nombre: "Matroide",                  prioridad: false, capitulo: "10. Matroides" },
      { id: "dp",           nombre: "Programación dinámica",     prioridad: false, capitulo: "11. DP en árboles y subconjuntos" },
      { id: "dpopt",        nombre: "Optimizar la dinámica",     prioridad: false, capitulo: "12. Optimizaciones de DP" },
      { id: "flujo",        nombre: "Flujo",                     prioridad: true,  capitulo: "13. Dinic y 14. Push-relabel" },
      { id: "montecarlo",   nombre: "Monte Carlo",               prioridad: false, capitulo: "15. Monte Carlo" }
    ]
  },
  {
    id: "intratabilidad",
    nombre: "Noche 3. Intratabilidad",
    sellos: [
      { id: "pnp",          nombre: "P y NP",                    prioridad: false, capitulo: "16. P, NP y reducciones" },
      { id: "cook",         nombre: "El primer completo",        prioridad: false, capitulo: "17. Cook-Levin" },
      { id: "grafos",       nombre: "Grafos",                    prioridad: false, capitulo: "18. Reducciones a grafos" },
      { id: "numeros",      nombre: "Números y recorridos",      prioridad: true,  capitulo: "19. Reducciones a números" },
      { id: "exacto",       nombre: "Exacto",                    prioridad: false, capitulo: "20. Algoritmos exactos" },
      { id: "aproximacion", nombre: "Aproximación",              prioridad: true,  capitulo: "21. Aproximación" },
      { id: "tsp",          nombre: "TSP y redondeo",            prioridad: false, capitulo: "22. TSP métrico y programación lineal" },
      { id: "esquemas",     nombre: "Esquemas",                  prioridad: false, capitulo: "23. Esquemas de aproximación" }
    ]
  }
];

function todosLosSellos() {
  const lista = [];
  NOCHES.forEach(function (noche) {
    noche.sellos.forEach(function (sello) {
      lista.push({
        id: sello.id,
        nombre: sello.nombre,
        prioridad: sello.prioridad,
        capitulo: sello.capitulo,
        noche: noche.id,
        nocheNombre: noche.nombre
      });
    });
  });
  return lista;
}

function selloPorId(id) {
  return todosLosSellos().filter(function (s) { return s.id === id; })[0] || null;
}
