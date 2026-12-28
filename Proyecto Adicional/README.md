# Turno de noche en el Archivo General

Proyecto de cierre de **Diseño y Análisis de Algoritmos** (Facultad de Matemática y Computación, Universidad de La Habana).

Este repositorio es el proyecto a desarrollar: un juego en el que una guardia nocturna en el archivo recorre las habilidades con las que el curso, y un examen típico de la asignatura, deciden si el estudiante aprobó. Las conferencias, el libro, los ejercicios de cada capítulo y los resúmenes de cada parte se leen primero en la carpeta [`2026/`](../2026) de este repositorio. Esa carpeta es la copia ya descargada de `Lectures/2026`: los archivos están en disco y se abren antes que los del repositorio de GitHub, que hay que bajar para usarlos. El remoto queda como origen, y de ahí se descarga lo que esa copia todavía no traiga.

- Copia local, la que se abre primero: [`2026/`](../2026)
- Repositorio, con todas las conferencias: [github.com/matcom/algos](https://github.com/matcom/algos)
- La misma carpeta de conferencias en GitHub: [`Lectures/2026/`](https://github.com/matcom/algos/tree/main/Lectures/2026)
- Plan de la asignatura: [`2026/plan.md`](../2026/plan.md). El mismo archivo en GitHub: [`Lectures/2026/plan.md`](https://github.com/matcom/algos/blob/main/Lectures/2026/plan.md)
- Libro: la fuente ya descargada está en [`2026/libro/`](../2026/libro). El sitio publicado y el PDF armado, que la copia local no incluye, siguen en [matcom.github.io/algos](https://matcom.github.io/algos/) y [PDF](https://matcom.github.io/algos/daa.pdf)

Cada sello de abajo dice a qué capítulo de [`2026/`](../2026) corresponde. Al lado queda el enlace a GitHub, para el archivo que todavía haya que descargar. La demostración que el estudiante escribe usa la forma de respuesta de ese capítulo.

## Qué se desarrolla

Un sitio jugable. El estudiante es el archivista de guardia. Hay un solo envío, y las tres noches le hacen preguntas distintas sobre los mismos objetos. Se entra como a un juego: la portada cuenta de qué va la guardia, cada nivel se presenta con un relato y la partida pide decisiones que pueden ganar o perder. Cada sello se marca solo si en la partida ocurrió el paso del que sale la demostración. La bitácora guarda la instancia y deja el texto de la prueba en blanco, para escribirlo a mano.

El envío tiene expedientes con sello y grosor, disputas entre ellos, lectores que llegan con plazo, pasillos con capacidad y un vigilante que recorre las salas.

El proyecto no sustituye los ejercicios de cada capítulo ni los parciales. Es la pieza en la que esas habilidades se ven juntas y se pueden mostrar en una exposición.

## Subconjunto que se prioriza

De los dieciocho sellos se construyen primero seis, dos por noche. Cada par obliga a escribir la forma de respuesta de esa parte del curso, y los seis se pueden mostrar en pantalla porque el paso del que sale la prueba es un movimiento de expedientes, de flujo o de carritos.

| Noche | Sello | Habilidad principal que queda escrita |
|---|---|---|
| Fundamentos | El ciclo | Algoritmo, invariante, costo y cota mínima |
| Fundamentos | Correctitud | Invariante, y el caso en que el atajo falla |
| Estrategias | Goloso | Intercambio |
| Estrategias | Flujo | El corte de la red residual iguala al flujo |
| Intratabilidad | Números y recorridos | Reducción en las dos direcciones |
| Intratabilidad | Aproximación | Algoritmo, factibilidad, cota del óptimo, razón y tiempo |

Los otros doce sellos siguen descritos en las noches. Entran después, sobre el mismo envío y la misma bitácora. La primera exposición usa uno de estos seis por noche.

## Cómo se desarrolla

El juego es un sitio web. Se escribe en HTML, CSS y JavaScript, y se abre en el navegador: en la exposición no hay nada que instalar. El dibujo va en SVG, para que la pila, las salas, los pasillos y los carritos se vean nítidos, se animen y se pueda hacer clic en ellos. Un sello se marca cuando en la escena ocurrió el paso crítico, y la bitácora, en el mismo sitio, guarda esa instancia y deja el texto de la prueba en blanco. Se puede exportar.

El orden es el de las noches. Primero el cascarón: un envío de expedientes con sello y grosor, el plano del archivo y la bitácora vacía. Después las seis escenas, cada una sobre ese mismo envío. El calendario de tres semanas está en [`schedule.md`](schedule.md). La primera semana cierra el cascarón y los seis sellos. Las otras dos se reparten el resto, con la misma carga de días.

## Cómo se juega

El sitio se recorre por pantallas: portada, salas, relato, partida y resultado. Quien entra tiene que entender, sin haber leído el curso, que está en una guardia nocturna y que puede ganar o perder.

La **portada** presenta el juego en párrafos. Dice dónde está el jugador, qué piezas hay sobre el mostrador y que cada nivel es un sello sobre esas mismas piezas. De ahí se puede elegir una sala o conocer el envío.

Cada **nivel** se abre con un relato, escrito en párrafos. El relato cuenta la noche, el problema y lo que el jugador puede hacer, en el tono de una historia. Una persona que quiera jugar tiene que poder leerlo y querer entrar.

La **partida** es interactiva. El jugador decide sobre las piezas: elige un frente, pone un encargo en un escritorio, propone un orden, empuja por un pasillo o reparte carritos. Esa decisión tiene consecuencia. Si cierra el paso crítico, gana. Si deja la escena en un estado que el problema no admite, comete un error: la partida no avanza, se dice por qué eso está mal y qué debería hacer. Cada partida admite cinco errores. Al quinto, se pierde y hay que empezarla de nuevo. Esta regla vale para El ciclo, para el recorrido del envío y para cada sello que se construya después. La partida se juega eligiendo sobre las piezas.

El **resultado** dice si la partida terminó, si ganó y si perdió. Cuando hay sello, dice también si quedó marcado. Salir a medias deja la partida incompleta. Perder permite volver a intentarlo. Ganar un sello guarda la instancia; la prueba sigue en blanco.

Las explicaciones dentro de la partida hablan como una persona en la guardia: qué acaba de pasar, qué se iluminó y por qué esa elección cerró o rompió la noche. El mismo criterio vale para cada sello que se construya después.

### El ciclo, en la partida

La escena es la pila de expedientes y la tabla de disputas, vacía al empezar. El relato dice quién entrega la pila, qué expedientes trae y que el jugador es el archivista que la recibe. La misión principal es ordenar la pila por sello. Para esa misión se parte la fila y se rellena la tabla. Una disputa es un par en el que el expediente de más a la izquierda tiene sello mayor que otro de más a la derecha. El jugador elige en qué punto parte cada tramo, y el árbol muestra cada tramo en bloques, como \(\lvert 4 \rvert 1 \rvert 7 \rvert 3 \rvert\). En cada mezcla elige qué frente sale, y tiene que salir el de sello menor. Cuando sale el frente derecho, elige el número que pone en la tabla. Un frente mayor o una cuenta falsa cuentan como error y no avanzan. Al quinto error pierde. Si ordena, cuenta bien y llena la tabla, gana. La bitácora guarda la permutación, la tabla y el hueco para el invariante, la recurrencia \(T(n)=2T(n/2)+O(n)\) y la cota \(\lceil\log_2 n!\rceil\).

### Correctitud

La escena es la fila de firmas de los notarios. El contador de Boyer-Moore sube o baja con cada firma, y el candidato se ve en el escritorio. El jugador decide si sigue el contador o si cree el atajo que mira solo el final. En el envío preparado, creerle al atajo pierde el sello. Seguir el invariante marca el paso en el que el atajo deja de sostenerse. La bitácora guarda la fila y el hueco para el invariante y para ese caso.

### Goloso

La escena es la cola de lectores, cada uno con duración y plazo, sobre una línea de tiempo. El jugador propone el orden de atención. Un orden con plazos invertidos se puede corregir cambiando dos vecinos, y al deshacer la inversión el retraso máximo no empeora. Dejar la inversión pierde la noche. La bitácora guarda plazos, duraciones y el hueco para el intercambio.

### Flujo

La escena es el plano de salas y pasillos, con la capacidad escrita en cada pasillo. El jugador elige por dónde empujar. Un primer camino deja el envío lejos del máximo. Si no puede deshacer un envío mal mandado, la noche se atasca. Después se dibuja la red por niveles y se aumenta por caminos de la fase. Al cerrarse, los pasillos del corte, leídos en la red residual, se colorean, y el número del corte queda al lado del flujo. La bitácora guarda el grafo, el flujo y el corte, y el hueco para Max-Flow Min-Cut.

### Números y recorridos

La escena son dos carritos de la misma carga y los expedientes con su grosor. Se parte de una suma de subconjuntos con meta \(T\) y suma \(S\), y se ven entrar los dos legajos de grosor \(T+1\) y \(S-T+1\). El jugador reparte. Si pone esos dos legajos juntos, el carrito se pasa y pierde. Separados, la escena marca que no caben juntos y que el carrito del legajo \(S-T+1\) completa exactamente \(T\). La bitácora guarda \(S\), \(T\), los grosores y el hueco para las dos direcciones de la reducción.

### Aproximación

La escena es el grafo de disputas. El jugador elige aristas que no se toquen. De cada arista elegida entran al cubrimiento los dos extremos. Si deja una disputa sin cubrir, pierde. El tamaño del emparejamiento es una cota del óptimo, y la razón \(2\) sale de comparar el cubrimiento con esa cota. La bitácora guarda el grafo, el emparejamiento, el cubrimiento y el hueco para los cinco pasos de la aproximación.

## Cómo se demuestra que da para aprobar

Hay dieciocho sellos, agrupados en las tres partes del curso. El edificio marca un sello cuando el paso crítico ocurrió en la partida: la mezcla sumó lo que tenía que sumar, el atajo falló en el caso que el invariante nombra, el corte leído de la red residual igualó al flujo, los dos legajos falsos quedaron en carritos distintos, la razón de aproximación salió de la cota del óptimo.

En la oral se recorren tres sellos, uno por noche. La forma es la del examen:

- **Fundamentos.** Modelo, algoritmo, correctitud, costo y cota mínima.
- **Estrategias.** La demostración propia de la técnica: recurrencia, variables indicadoras, intercambio o matroide, optimalidad del estado, certificado de flujo, o probabilidad de error para toda entrada.
- **Intratabilidad.** Los cuatro pasos de una reducción, o los cinco de una aproximación: algoritmo, factibilidad, cota calculable del óptimo, razón y tiempo.

Las demostraciones de correctitud, los análisis, las cotas mínimas, las reducciones y las garantías de aproximación o de probabilidad se escriben a mano en la bitácora. Implementar, probar y depurar el sitio con ayuda de IA está permitido si se declara, como fija el [plan del curso](../2026/plan.md) ([en GitHub](https://github.com/matcom/algos/blob/main/Lectures/2026/plan.md)).

## Noche 1. Fundamentos

Cubre los capítulos 1 a 5 de la copia local [`2026/`](../2026). La misma carpeta en GitHub: [`Lectures/2026/`](https://github.com/matcom/algos/tree/main/Lectures/2026).

| Sello | Capítulo | Qué se hace con el envío | Qué queda escrito |
|---|---|---|---|
| Modelo | [01. Eficiencia](../2026/01-eficiencia) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/01-eficiencia) | El número de registro se mira en dígitos. Probar divisores hasta su raíz se cuenta en bits | Modelo, tamaño de la entrada en bits, costo exponencial en ese tamaño |
| El ciclo | [02. Oficio](../2026/02-oficio-algoritmico) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/02-oficio-algoritmico) y [05. Cotas](../2026/05-cotas-minimas) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/05-cotas-minimas) | La tabla de disputas: para cada expediente, cuántos de la izquierda tienen sello mayor | Algoritmo, invariante de la mezcla, \(T(n)=2T(n/2)+O(n)\), cota \(\lceil\log_2 n!\rceil\) |
| Información y adversario | [05. Cotas mínimas](../2026/05-cotas-minimas) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/05-cotas-minimas) | El sello máximo, y el segundo mayor por torneo | La información da \(\log_2 n\) para el máximo. El adversario da \(n-1\) y \(n+\lceil\log_2 n\rceil-2\) |
| Correctitud | [03. Correctitud](../2026/03-correctitud) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/03-correctitud) | Qué notario firmó más de la mitad. Lectores y mesas con preferencias | Invariante de Boyer-Moore, con el atajo del contador enfrentado al caso que lo hace fallar. Gale-Shapley: potencial, estabilidad y optimalidad de quien propone por primer fallo |
| Amortizado | [04. Análisis amortizado](../2026/04-amortizado) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/04-amortizado) | La ventanilla es una cola de dos pilas. Los expedientes del mismo legajo se unen por rango y con compresión | Potencial, costo de una secuencia, y que una operación suelta puede costar \(\Theta(n)\) |

La tabla de disputas es el problema largo de esta noche. Los sellos son distintos. Una disputa es un par de posiciones \(i<j\) con sello mayor en \(i\). La tabla anota, para cada expediente, cuántas disputas lo tienen como el de la derecha. Cada permutación produce una tabla distinta, así que hay \(n!\) salidas. En comparaciones, la altura es al menos \(\lceil\log_2 n!\rceil\).

La mezcla parte la pila, resuelve cada mitad y combina. Al tomar el frente derecho mientras a la izquierda quedan \(k\) expedientes, esos \(k\) son exactamente sus disputas en la otra mitad, porque esa mitad ya está ordenada. La recurrencia cierra en el mismo orden que la cota.

## Noche 2. Estrategias

Cubre los capítulos 6 a 15 de [`2026/`](../2026). En GitHub, los mismos capítulos están bajo [`Lectures/2026/`](https://github.com/matcom/algos/tree/main/Lectures/2026).

| Sello | Capítulo | Qué se hace con el envío | Qué queda escrito |
|---|---|---|---|
| Divide y vencerás | [06. Divide y vencerás](../2026/06-divide-y-venceras) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/06-divide-y-venceras) | Multiplicar dos números de catálogo partiendo en mitades. Elegir el expediente mediano sin ordenar toda la pila | \(T(n)=3T(n/2)+O(n)\). La selección con \(T(n)\le T(n/5)+T(7n/10)+O(n)\), y por qué las dos fracciones suman menos de 1 |
| Otra representación | [07. FFT](../2026/07-fft) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/07-fft) | Cuántos pares de sellos suman cada código, pasando por polinomios | \(O(n\log n)\) operaciones sobre coeficientes, y en qué modelo esa cuenta deja de ser el costo en bits |
| Las Vegas | [08. Las Vegas](../2026/08-las-vegas) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/08-las-vegas) | Ordenar la pila. Un pivote fijo se hunde si llega ordenada. El pivote al azar no | Indicadoras: \(i\) y \(j\) se comparan con probabilidad \(2/(j-i+1)\). Esperanza \(O(n\log n)\) para toda entrada |
| Goloso | [09. Golosos](../2026/09-golosos) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/09-golosos) | Lectores con plazo: minimizar el retraso máximo. El mostrador guarda \(k\) expedientes | Intercambio de inversiones. Belady, transformando una planificación paso a paso |
| Matroide | [10. Matroides](../2026/10-matroides) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/10-matroides) | Cada trámite de la noche dura una unidad, tiene plazo y penalización | El sistema es un matroide y el goloso es óptimo para cualquier peso. Un contraejemplo de solapes, donde el intercambio falla |
| Programación dinámica | [11. DP en árboles y subconjuntos](../2026/11-dp-arboles-subconjuntos) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/11-dp-arboles-subconjuntos) | En el árbol de estanterías, peso máximo sin tomar una caja y su padre. Con pocas salas, el recorrido del vigilante | El estado es la frontera. Optimalidad en las dos direcciones. Costos \(O(n)\) y \(O(2^n n^2)\) |
| Optimizar la dinámica | [12. Optimizaciones de DP](../2026/12-dp-optimizaciones) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/12-dp-optimizaciones) | Árbol de búsqueda del catálogo según la frecuencia de consulta. Dos copias dañadas del mismo legajo | Knuth: la raíz óptima es monótona y la franja baja el costo a \(O(n^2)\). Hirschberg: memoria lineal |
| Flujo | [13. Dinic](../2026/13-dinic) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/13-dinic) y [14. Push-relabel](../2026/14-push-relabel) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/14-push-relabel) | Pasillos con capacidad. Un camino malo, luego niveles, luego empujar y reetiquetar el mismo envío | Max-Flow Min-Cut, con el corte de la residual como certificado. La distancia sube en cada fase de Dinic. El potencial de las alturas en push-relabel |
| Monte Carlo | [15. Monte Carlo](../2026/15-monte-carlo) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/15-monte-carlo) | Comprobar el producto de dos índices. Corte mínimo global de los pasillos | Freivalds: error a lo sumo \(1/2\) por ronda, y la misma moneda no amplifica. Karger: al menos \(2/(n(n-1))\) por corrida, con monedas nuevas al repetir |

En el carrito de la fila ya ordenada hay además un goloso de empaque contiguo: el viaje se llena hasta el primer expediente que no cabe. Cualquier solución puede adelantar su primer corte hasta ese punto sin pasar de la capacidad. Después de ordenar, el barrido es lineal. Sirve dentro de la noche, junto al retraso máximo. La técnica que el sello de goloso exige demostrar con intercambio es la de los plazos.

## Noche 3. Intratabilidad

Cubre los capítulos 16 a 23 de [`2026/`](../2026). En GitHub, los mismos capítulos están bajo [`Lectures/2026/`](https://github.com/matcom/algos/tree/main/Lectures/2026).

| Sello | Capítulo | Qué se hace con el envío | Qué queda escrito |
|---|---|---|---|
| P y NP | [16. P, NP y reducciones](../2026/16-p-np) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/16-p-np) | Un reparto se comprueba sumando. La misma pregunta se mira como decisión y como optimización | Certificado, verificador polinomial, y por qué basta la decisión |
| El primer completo | [17. Cook-Levin](../2026/17-cook-levin) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/17-cook-levin) | Una máquina de pocos pasos y su tabla de configuraciones. Una ventana se escribe como cláusula | La tabla acepta si y solo si la máquina acepta. De SAT a 3-SAT, partiendo una cláusula larga |
| Grafos | [18. Reducciones a grafos](../2026/18-reducciones-grafos) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/18-reducciones-grafos) | Cada cargo tiene tres versiones. Hay que elegir una por cargo sin incompatibles. De ahí, clique, cubrimiento y tres tintas en las salas | Pertenencia, problema conocido, construcción y costo, las dos direcciones. El gadget de la tinta se comprueba en sus casos chicos |
| Números y recorridos | [19. Reducciones a números](../2026/19-reducciones-numeros) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/19-reducciones-numeros) | El vigilante entra a cada sala una vez. Los grosores y una meta. La mochila del carrito | Ciclo hamiltoniano a TSP. Suma de subconjuntos a partición, con los legajos \(T+1\) y \(S-T+1\), y de ahí a mochila |
| Exacto | [20. Algoritmos exactos](../2026/20-exactos) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/20-exactos) | La mochila se poda con la cota fraccionaria. En el grafo de disputas, un cubrimiento de tamaño \(k\) se ramifica | La poda solo descarta lo que la cota demuestra que no mejora. El cubrimiento parametrizado queda en \(O(2^k(n+m))\) |
| Aproximación | [21. Aproximación](../2026/21-aproximacion) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/21-aproximacion) | Cubrimiento por emparejamiento. Cargos cubiertos por el goloso. Varios carritos y la regla de Graham | Algoritmo, factibilidad, cota calculable del óptimo, razón y tiempo. Razones \(2\), \(H_n\) y \(2-1/m\) |
| TSP y redondeo | [22. TSP métrico y programación lineal](../2026/22-tsp-lp) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/22-tsp-lp) | El plano del archivo, con distancias de pasillo. Árbol doble, luego Christofides. Un cubrimiento con pesos se relaja y se redondea | Razones \(2\) y \(3/2\) contra el árbol mínimo. Sin desigualdad triangular, una distancia inflada rompe cualquier razón constante. Redondeo de la relajación lineal, razón \(2\) |
| Esquemas | [23. Esquemas de aproximación](../2026/23-esquemas) · [GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/23-esquemas) | Los valores de la mochila se redondean para quedar a factor \(1-\varepsilon\). Luego, muchos carritos de la misma carga | FPTAS en tiempo polinomial en \(n\) y en \(1/\varepsilon\). 3-partición explica por qué ese esquema no pasa a un problema que sigue difícil con números chicos |

La partición de los dos carritos se reduce desde suma de subconjuntos. Si los grosores suman \(S\) y la meta es \(T\), con \(0\le T\le S\), se agregan legajos de grosor \(T+1\) y \(S-T+1\). La suma nueva es \(2(S+1)\). Esos dos legajos juntos pesan \(S+2\), así que no caben en un carrito de carga \(S+1\). El carrito del legajo \(S-T+1\) completa exactamente \(T\) con expedientes originales. Al revés, un subconjunto que suma \(T\) se sube con \(S-T+1\), y el complemento con \(T+1\).

## Entrega

- El sitio, con las tres noches y, al menos, los seis sellos priorizados: El ciclo, Correctitud, Goloso, Flujo, Números y recorridos, y Aproximación.
- La bitácora exportada de una partida completa: la instancia de cada sello y la demostración escrita a mano.
- Una exposición que recorre un sello de cada noche sobre esa partida.

El capítulo 24 del curso, el [epílogo](../2026/24-epilogo) ([en GitHub](https://github.com/matcom/algos/tree/main/Lectures/2026/24-epilogo)), no es un sello jugable. La bitácora puede citarlo cuando una cota del edificio dependa de una hipótesis, y tiene que decir de cuál.
