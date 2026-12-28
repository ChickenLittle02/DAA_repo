# Plan de tres semanas

Calendario para terminar el juego descrito en [`README.md`](README.md). Cada semana son cinco días de trabajo, y las tres cierran una carga parecida.

Un día construye un sello largo, o dos sellos más cortos. El cascarón ocupa un día, igual que un sello largo. Cada sello, prioritario o posterior, es el mismo paquete: la escena marca el paso crítico, la bitácora guarda la instancia y la prueba queda escrita a mano ese mismo día. Así la última semana no hereda las demostraciones de las anteriores.

Los seis sellos prioritarios se terminan en la semana 1, antes de abrir el resto. El cascarón entra en esa semana, así que son seis sellos y no ocho. Las semanas 2 y 3 construyen ocho sellos cada una, sobre el mismo envío y la misma bitácora.

| Semana | Sellos | Días de un solo bloque | Días de dos sellos | Qué queda cerrado |
|---|---|---|---|---|
| 1 | 6, más el cascarón | Cascarón, El ciclo, Flujo | Correctitud y Goloso; Números y recorridos y Aproximación | El subconjunto prioritario, exportable |
| 2 | 8 | Divide y vencerás, Programación dinámica | Modelo e Información y adversario; Amortizado y Las Vegas; Otra representación y Matroide | La noche 1 completa, y cinco sellos de la noche 2 |
| 3 | 8 | Grafos, TSP y redondeo | Optimizar la dinámica y Monte Carlo; P y NP y El primer completo; Exacto y Esquemas | Las noches 2 y 3 completas, y la entrega |

Al cerrar la semana 1 ya se puede mostrar la entrega mínima del README: los seis sellos, la bitácora de esa partida y un sello de cada noche. Las semanas 2 y 3 completan el conjunto con el mismo ritmo.

Las conferencias se leen en la carpeta [`2026/`](../2026) de este repositorio, el día en que se construye el sello. Esa copia ya está en disco. El repositorio [github.com/matcom/algos](https://github.com/matcom/algos) se abre cuando el archivo que hace falta no está en esa carpeta y hay que descargarlo. El plan de la asignatura es [`2026/plan.md`](../2026/plan.md): la prueba se escribe a mano, y la ayuda de IA para implementar, probar y depurar se declara.

El sitio es HTML, CSS y JavaScript, con el dibujo en SVG, y se abre en el navegador.

## Cómo tiene que sentirse cada día

Cada sello que se construye sigue las mismas pautas de juego, además del paso crítico y de la bitácora.

La portada cuenta de qué va la guardia, en párrafos, para que una persona que quiera jugar entienda el envío y las tres noches antes de elegir. Cada nivel se presenta con un relato: la noche, el problema y lo que se puede hacer, en forma de historia. En la partida el jugador decide sobre las piezas. Un error no deja avanzar: la escena dice por qué está mal y qué debería hacer. Cada partida admite cinco errores. Al quinto se pierde y hay que empezarla de nuevo. El resultado dice si terminó, si ganó y si perdió. Las explicaciones de la escena hablan como alguien en la guardia: qué acaba de pasar y por qué esa elección cerró o rompió la noche.

Un día cierra el sello cuando hay una elección del jugador, la regla de los cinco errores y una forma de ganar ligada al paso crítico.

## Semana 1. Cascarón y los seis sellos

El envío se fija el día 1. Las escenas posteriores leen esos mismos expedientes, plazos, pasillos y grosores. Esta semana tiene tres días de un solo bloque y dos días de dos sellos, que es la misma mezcla que las semanas siguientes.

### Día 1. El cascarón

Leer [`2026/plan.md`](../2026/plan.md). Definir el envío: expedientes con sello y grosor, la tabla de disputas vacía, la fila de firmas, lectores con duración y plazo, el grafo de salas y pasillos con capacidad, y los dos carritos. Dejar el formato de la bitácora: instancia por sello y hueco para la prueba.

La página abre con una portada que cuenta la guardia en párrafos, deja elegir sala y presenta cada nivel con un relato. El recorrido del envío termina con tres encargos: el jugador los pone en la pila, los carritos o el plano. Un cruce no avanza, cuenta como error y, al quinto, pierde el recorrido. La lista de sellos existe desde este día, y un sello se marca solo cuando una escena avisa que ocurrió su paso crítico. Exportar guarda la instancia aunque la prueba siga en blanco.

### Día 2. El ciclo

Leer [`2026/02-oficio-algoritmico`](../2026/02-oficio-algoritmico) y [`2026/05-cotas-minimas`](../2026/05-cotas-minimas). El relato cuenta quién entrega la pila de expedientes, qué trae, quién la recibe, que la misión principal es ordenar, qué es una disputa y para qué se mezcla. El jugador elige el punto de cada corte y ve crecer el árbol en bloques. En cada mezcla elige el frente que sale. Sacar el sello mayor no avanza y cuenta como error. Cuando sale el frente derecho, elige el número que pone en la tabla. Una cuenta falsa tampoco avanza. Al quinto error pierde y tiene que empezar de nuevo. Si parte, mezcla bien, cuenta bien y llena la tabla, gana. La bitácora guarda la permutación y la tabla, con el hueco del invariante, de \(T(n)=2T(n/2)+O(n)\) y de \(\lceil\log_2 n!\rceil\). Escribir esa prueba antes de cerrar el día.

### Día 3. Correctitud y Goloso

Dos sellos, cada uno con su paso crítico.

Leer [`2026/03-correctitud`](../2026/03-correctitud). El relato presenta la fila de firmas. El jugador mueve el contador de Boyer-Moore y decide si cree el atajo del candidato final. En el envío preparado, ese atajo se equivoca: creerle pierde el sello. Seguir el invariante marca el paso en que deja de sostenerlo. En la misma escena, Gale-Shapley cierra el sello: potencial, estabilidad y optimalidad de quien propone. La bitácora guarda la fila y ese caso. Escribir la prueba.

Leer [`2026/09-golosos`](../2026/09-golosos). El relato presenta a los lectores, con duración y plazo. El jugador propone el orden de atención. Si deja una inversión de plazos, puede perder. Si la deshace, la escena muestra que el retraso máximo no empeora. Belady queda en la misma escena, como el otro goloso de este sello. Escribir el intercambio.

### Día 4. Flujo

Leer [`2026/13-dinic`](../2026/13-dinic) y [`2026/14-push-relabel`](../2026/14-push-relabel). El relato presenta el plano y la capacidad de cada pasillo. El jugador elige por dónde empujar. Un camino malo se queda lejos del máximo, y un envío que no se puede deshacer atasca la noche. Después se dibuja la red por niveles, se aumenta por los caminos de la fase y, al cerrar, se colorean los pasillos del corte en la red residual. El número del corte queda al lado del flujo. El mismo día termina con un empujón y una reetiqueta en ese plano, para dejar escrito el potencial de las alturas sin reabrir el sello. La bitácora guarda el grafo, el flujo y el corte. Escribir el certificado de Max-Flow Min-Cut.

### Día 5. Números y recorridos, y Aproximación

Dos sellos, y al final la exportación de los seis.

Leer [`2026/19-reducciones-numeros`](../2026/19-reducciones-numeros). El relato presenta los dos carritos. Desde una suma de subconjuntos con meta \(T\) y suma \(S\) entran los legajos de grosor \(T+1\) y \(S-T+1\). El jugador reparte. Poner esos dos legajos juntos pierde la noche. Separados, la escena marca que no caben juntos y que el carrito del legajo \(S-T+1\) completa exactamente \(T\). El ciclo hamiltoniano hacia TSP y el paso a la mochila quedan en la misma escena, porque son este sello. Escribir las dos direcciones.

Leer [`2026/21-aproximacion`](../2026/21-aproximacion). El relato presenta el grafo de disputas. El jugador elige aristas que no se toquen. De cada una entran al cubrimiento los dos extremos. Dejar una disputa sin cubrir pierde el sello. La razón \(2\) sale de comparar el cubrimiento con el tamaño del emparejamiento. Las razones \(H_n\) y \(2-1/m\) cierran el mismo sello. Escribir los cinco pasos.

Exportar la partida de los seis. Comprobar que se puede exponer uno por noche: El ciclo o Correctitud, Goloso o Flujo, Números y recorridos o Aproximación. Declarar la ayuda de IA, como pide [`2026/plan.md`](../2026/plan.md).

**Cierre de la semana.** Los seis sellos prioritarios están jugados, marcados y escritos. Con esta partida se cumple la entrega mínima del README.

## Semana 2. Ocho sellos, de Fundamentos a la programación dinámica

Misma medida que la semana 1: dos días de un sello largo y tres días de dos sellos. Se reutilizan el envío, el plano, el avance paso a paso y la bitácora.

### Día 1. Modelo, e Información y adversario

Leer [`2026/01-eficiencia`](../2026/01-eficiencia). El número de registro se mira en dígitos, y probar divisores hasta la raíz se cuenta en bits. La bitácora guarda el modelo y el tamaño de la entrada. Escribir esa prueba.

Leer la parte de adversario de [`2026/05-cotas-minimas`](../2026/05-cotas-minimas). El sello máximo y el segundo mayor salen de un torneo. La información da \(\log_2 n\) para el máximo. El adversario da \(n-1\) y \(n+\lceil\log_2 n\rceil-2\). Escribir las dos cotas.

### Día 2. Amortizado y Las Vegas

Leer [`2026/04-amortizado`](../2026/04-amortizado). La ventanilla es una cola de dos pilas. Los expedientes del mismo legajo se unen por rango y con compresión. La bitácora guarda el potencial, el costo de la secuencia y el caso en que una operación suelta cuesta \(\Theta(n)\). Escribirlo.

Leer [`2026/08-las-vegas`](../2026/08-las-vegas). Usa la pila del ciclo. Un pivote fijo se hunde si la pila llega ordenada. El pivote al azar no. Las indicadoras muestran que \(i\) y \(j\) se comparan con probabilidad \(2/(j-i+1)\), y la esperanza es \(O(n\log n)\) para toda entrada. Escribirlo.

Con Amortizado, la noche 1 queda completa.

### Día 3. Divide y vencerás

Leer [`2026/06-divide-y-venceras`](../2026/06-divide-y-venceras). Dos números de catálogo se multiplican partiendo en mitades, con \(T(n)=3T(n/2)+O(n)\). El expediente mediano se elige sin ordenar toda la pila, con \(T(n)\le T(n/5)+T(7n/10)+O(n)\). La escena marca por qué las dos fracciones suman menos de 1. Escribir las dos recurrencias.

### Día 4. Otra representación y Matroide

Leer [`2026/07-fft`](../2026/07-fft). Cuántos pares de sellos suman cada código, pasando por polinomios: \(O(n\log n)\) operaciones sobre coeficientes, y en qué modelo esa cuenta deja de ser el costo en bits. Escribirlo.

Leer [`2026/10-matroides`](../2026/10-matroides). Cada trámite dura una unidad, tiene plazo y penalización. El sistema es un matroide y el goloso es óptimo para cualquier peso. La escena incluye el contraejemplo de solapes, donde el intercambio falla. Escribir los dos.

### Día 5. Programación dinámica

Leer [`2026/11-dp-arboles-subconjuntos`](../2026/11-dp-arboles-subconjuntos). En el árbol de estanterías, el peso máximo sin tomar una caja y su padre. Con pocas salas, el recorrido del vigilante. El estado es la frontera, la optimalidad vale en las dos direcciones, y los costos son \(O(n)\) y \(O(2^n n^2)\). Escribirlo.

**Cierre de la semana.** Ocho sellos nuevos, con su prueba. Quedan ocho para la semana 3: los dos que faltan de Estrategias y los seis que faltan de Intratabilidad.

## Semana 3. Los ocho sellos que faltan, y la entrega

Otra vez dos días de un sello largo y tres días de dos sellos. La exportación final y la exposición caben al cierre del último día, porque cada prueba ya se escribió el día de su sello.

### Día 1. Optimizar la dinámica y Monte Carlo

Leer [`2026/12-dp-optimizaciones`](../2026/12-dp-optimizaciones). El árbol de búsqueda del catálogo según la frecuencia de consulta: la raíz óptima es monótona y la franja baja el costo a \(O(n^2)\). Dos copias dañadas del mismo legajo cierran Hirschberg, con memoria lineal. Escribir los dos.

Leer [`2026/15-monte-carlo`](../2026/15-monte-carlo). Freivalds comprueba el producto de dos índices: error a lo sumo \(1/2\) por ronda, y la misma moneda no amplifica. Karger da un corte mínimo global de los pasillos, al menos \(2/(n(n-1))\) por corrida, con monedas nuevas al repetir. Escribir las dos cotas.

Con este día, la noche 2 queda completa.

### Día 2. P y NP, y El primer completo

Leer [`2026/16-p-np`](../2026/16-p-np). Un reparto se comprueba sumando. La misma pregunta se mira como decisión y como optimización. La bitácora guarda el certificado, el verificador polinomial y por qué basta la decisión. Escribirlo.

Leer [`2026/17-cook-levin`](../2026/17-cook-levin). Una máquina de pocos pasos y su tabla de configuraciones. Una ventana se escribe como cláusula. La tabla acepta si y solo si la máquina acepta. De SAT a 3-SAT, partiendo una cláusula larga. Escribir las dos direcciones.

### Día 3. Grafos

Leer [`2026/18-reducciones-grafos`](../2026/18-reducciones-grafos). Cada cargo tiene tres versiones, y hay que elegir una por cargo sin incompatibles. De ahí salen clique, cubrimiento y tres tintas en las salas. La escena marca pertenencia, problema conocido, construcción y costo, en las dos direcciones. El gadget de la tinta se comprueba en sus casos chicos. Escribir la reducción.

### Día 4. Exacto y Esquemas

Leer [`2026/20-exactos`](../2026/20-exactos). La mochila se poda con la cota fraccionaria, y la poda solo descarta lo que la cota demuestra que no mejora. En el grafo de disputas, un cubrimiento de tamaño \(k\) se ramifica y queda en \(O(2^k(n+m))\). Escribirlo.

Leer [`2026/23-esquemas`](../2026/23-esquemas). Los valores de la mochila se redondean para quedar a factor \(1-\varepsilon\). El tiempo es polinomial en \(n\) y en \(1/\varepsilon\). Los carritos de la misma carga, con 3-partición, muestran por qué ese esquema no pasa a un problema que sigue difícil con números chicos. Escribirlo.

### Día 5. TSP y redondeo, y la entrega

Leer [`2026/22-tsp-lp`](../2026/22-tsp-lp). El plano del archivo usa distancias de pasillo. La escena recorre el árbol doble, Christofides y el cubrimiento con pesos que se relaja y se redondea. Quedan escritas las razones \(2\) y \(3/2\) contra el árbol mínimo, el caso en que una distancia inflada rompe cualquier razón constante, y el redondeo de razón \(2\).

Leer [`2026/24-epilogo`](../2026/24-epilogo). No es un sello. Si alguna cota del edificio depende de una hipótesis, la bitácora dice cuál.

Exportar una partida en la que cada sello de las tres noches tiene instancia y demostración a mano. Recorrer en voz alta un sello de cada noche sobre esa partida. Comprobar que el sitio abre en el navegador.

**Cierre de la semana.** Los ocho sellos de esta semana pesan lo mismo que los ocho de la semana 2. El conjunto del proyecto está jugable: el sitio, la bitácora exportada de la partida completa y la exposición de un sello por noche.
