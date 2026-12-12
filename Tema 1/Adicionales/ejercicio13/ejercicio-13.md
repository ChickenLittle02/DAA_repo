# Ejercicio 13 — Splay sobre un camino, accediendo en orden

★★ · Conferencia 4.

## Enunciado

En un splay tree que empieza como un **camino de n nodos** se accede a las claves 1, 2, …, n en ese orden. Acota el costo total con el lema de acceso y la cuenta de la sección 5 de la conferencia 4, compáralo con lo que mide la sección 6, y responde si la cota es ajustada.


Solución:

 El árbol inicial es `camino(n)`: raíz n, y cada clave k es el hijo izquierdo de k + 1. La clave k está a profundidad n − k. Se accede a 1, 2, …, n en ese orden, haciendo splay de cada una. Costo real cᵢ = número de rotaciones del i-ésimo splay.
![Camino(n)](camino_n.jpeg)

### El caso de diez nodos

`visualizador_splay_tree.html` abre en `camino(10)`. La clave \(k\) está a profundidad \(10 - k\), así que la 1 está a profundidad 9. Cada fila es un acceso. La profundidad es la que tiene la clave justo antes de su splay. En este camino cada splay hace tantas rotaciones como esa profundidad: un zig-zig sube dos niveles con dos rotaciones, y el zig final sube uno con una. El acceso 1 es cuatro zig-zig y un zig, o sea 9 rotaciones, y deja el 1 en la raíz.

| acceso | profundidad | rotaciones | acumulado |
|---|---|---|---|
| 1 | 9 | 9 | 9 |
| 2 | 5 | 5 | 14 |
| 3 | 3 | 3 | 17 |
| 4 | 1 | 1 | 18 |
| 5 | 3 | 3 | 21 |
| 6 | 1 | 1 | 22 |
| 7 | 2 | 2 | 24 |
| 8 | 1 | 1 | 25 |
| 9 | 2 | 2 | 27 |
| 10 | 1 | 1 | 28 |

El 2 queda a profundidad 5 después del primer splay, y su acceso cuesta 5. A partir del 3 la clave siguiente está a profundidad 1, 2 o 3. Los diez accesos suman 28 rotaciones. Al terminar, el árbol vuelve a ser un camino: raíz 10, y cada clave es el hijo izquierdo de la siguiente.

La cota del lema para estos diez accesos, la del recuadro de la página, es

$$10\,(3\log_2 10 + 1) = 109.7.$$

El techo vale \(109.7 / 28 = 3.9\) veces el trabajo. Al acabar la secuencia la página marca 28 rotaciones y 109.7 en la cota. El caso general es esta misma cuenta, ya sin fijar el 10: el primer acceso cuesta \(n - 1\), y la suma de las cotas por acceso es \(n(3\log_2 n + 1)\).

Recordemos que para cada nodo $x$ del árbol:

* **$s(x)$ (tamaño):** número de nodos en el subárbol que tiene a $x$ por raíz (incluyendo a $x$).


* **$r(x) = \log_2 s(x)$ (rango):** el logaritmo en base 2 del tamaño del subárbol de $x$.


* **$\Phi = \sum_{x} r(x)$ (potencial):** la función de potencial del árbol es la suma de los rangos de todos sus nodos.


y el Lema de Acceso visto en la Conferencia afirma:

Si $t$ es la raíz del árbol y $x$ es el nodo al que se accede y sobre el cual se realiza la operación *splay*, el costo amortizado $\hat{c}$ de la operación está acotado por:

$$\hat{c} \le 3(r(t) - r(x)) + 1 = O(\log n)$$



Puesto que $s(t) = n \implies r(t) = \log_2 n$, y $r(x) \ge 0$ (ya que $s(x) \ge 1$), el costo amortizado por acceso siempre es $O(\log n)$. Para una secuencia de $m$ accesos sobre un árbol inicial de $n$ nodos, el costo real total $\sum c_i$ cumple:

$$\sum_{i=1}^{m} c_i \le \sum_{i=1}^{m} \hat{c}_i + (\Phi_0 - \Phi_m) \le m(3\log_2 n + 1) + \Phi_0$$




Luego la cota del lema vista en conferencia es que 
1. **Potencial inicial ($\Phi_0$):**
Un árbol que comienza siendo un **camino de $n$ nodos** tiene rangos $\log_2 1, \log_2 2, \dots, \log_2 n$. Su potencial inicial es:



$$\Phi_0 = \sum_{k=1}^n \log_2 k = \log_2(n!) = \Theta(n \log n)$$





2. **Cota de la suma amortizada:**
Al realizar la secuencia de $n$ accesos a las claves $1, 2, \dots, n$ ($m = n$), la cota amortizada dada por el Lema de Acceso para los $n$ accesos suma:

$$\sum_{i=1}^{n} \hat{c}_i \le n(3 \log_2 n + 1)$$





3. **Costo real total mediante la cuenta de la sección 5.**
La relación es \(\sum c_i = \sum \hat{c}_i + \Phi_0 - \Phi_n\). Como \(\Phi_n \ge 0\),

$$\text{Costo total} \le n(3 \log_2 n + 1) + \Phi_0.$$

\(\Phi_0 = \log_2(n!)\) es \(O(n \log n)\), y \(n(3\log_2 n + 1)\) también. Las dos piezas del techo son del mismo orden, así que

$$\text{Costo total} = O(n \log n).$$






Eso es un promedio de \(O(\log n)\) por acceso. El lema solo da este techo: la desigualdad no cierra por abajo, y de aquí no sale \(\Theta(n \log n)\). El orden del costo real lo dice la medición, y esa medición da \(\Theta(n)\). La cota no es ajustada.

Para comprobarlo, `splays_grafica.py` hace splay sobre `camino(n)` y accede a las claves 1, 2, …, n, para cada n desde 100 hasta 100 000. La cota de la tabla no sale de contar rotaciones: es la fórmula del lema, sumada sobre los n accesos,

$$\sum_{i=1}^{n} \hat{c}_i \le n(3\log_2 n + 1).$$

Ese número es la columna *cota del lema*. *Rotaciones (total)* es el costo real de la ronda, la suma de las rotaciones de los n accesos. *Por acceso* es ese total dividido entre n. *Por acceso según el lema* es la misma cota dividida entre n, o sea \(3\log_2 n + 1\): el presupuesto que el lema le asigna a cada acceso. La *razón cota/medido* es el cociente de la cota y las rotaciones totales, y dice cuántas veces el techo se pasa del trabajo real. \(\log_2 n\) queda al lado de esa razón, porque la razón crece con ese logaritmo.

| n | rotaciones (total) | por acceso | cota del lema | por acceso según el lema | razón cota/medido | \(\log_2 n\) |
|---|---|---|---|---|---|---|
| 100 | 416 | 4.16 | 2 093.2 | 20.93 | 5.03 | 6.64 |
| 200 | 840 | 4.20 | 4 786.3 | 23.93 | 5.70 | 7.64 |
| 400 | 1 732 | 4.33 | 10 772.6 | 26.93 | 6.22 | 8.64 |
| 800 | 3 490 | 4.36 | 23 945.3 | 29.93 | 6.86 | 9.64 |
| 1 600 | 7 024 | 4.39 | 52 690.5 | 32.93 | 7.50 | 10.64 |
| 3 200 | 14 100 | 4.41 | 114 981.0 | 35.93 | 8.15 | 11.64 |
| 6 400 | 28 216 | 4.41 | 249 162.0 | 38.93 | 8.83 | 12.64 |
| 12 500 | 55 152 | 4.41 | 522 861.5 | 41.83 | 9.48 | 13.61 |
| 25 000 | 110 310 | 4.41 | 1 120 723.0 | 44.83 | 10.16 | 14.61 |
| 50 000 | 220 688 | 4.41 | 2 391 446.1 | 47.83 | 10.84 | 15.61 |
| 100 000 | 441 426 | 4.41 | 5 082 892.1 | 50.83 | 11.51 | 16.61 |

El costo total de la ronda es la columna de rotaciones: hay n accesos y el total es n veces el promedio. Ese promedio pasa de 4.16 a 4.41 mientras n va de 100 a 100 000 y \(\log_2 n\) pasa de 6.64 a 16.61. Se queda en una constante c. Repetida n veces, el total es \(c \cdot n\), o sea \(\Theta(n)\). Se ve al duplicar n: las rotaciones también se duplican, 110 310, 220 688 y 441 426 al pasar de 25 000 a 50 000 y a 100 000. Para n = 100 000 el promedio es \(441\,426 / 100\,000 = 4.414\) rotaciones por acceso.

Si el costo siguiera el techo del lema, el promedio por acceso tendría que crecer como \(\log_2 n\). De n = 100 a n = 3 200, \(\log_2 n\) pasa de 6.64 a 11.64, un factor \(11.64/6.64 \approx 1.75\). El promedio medido, 4.16, pasaría a unos \(4.16 \times 1.75 \approx 7.3\). En la tabla se queda en 4.41, y la columna del lema sí hace ese recorrido: 20.93, 23.93, …, 35.93. La medición y el techo no van a la par.

Estructuralmente pasa porque el primer acceso se come el camino y deja el siguiente a mano. La clave 1 está a profundidad n − 1. Subirla cuesta n − 1 rotaciones. Al hacer splay de 1 el camino se parte y la clave 2 queda cerca de la raíz, así que el acceso a 2 es barato y deja el 3 cerca. De ahí en adelante cada clave llega casi preparada por la anterior. El pico de tamaño n se reparte entre los n accesos y el promedio se queda constante.

**Las dos series, acceso por acceso.** Con la misma tabla, `splays_grafica.py` dibuja el costo por acceso contra n. El eje horizontal son los once tamaños de la tabla, de 100 a 100 000. Van en escala logarítmica, con una marca en cada n de la tabla, para que el salto de 100 a 200 ocupe lo mismo que el de 50 000 a 100 000. El eje vertical son rotaciones por acceso. La serie azul es el costo real. La verde es la del lema, \(3\log_2 n + 1\). Las dos son puntos unidos por una línea.

![Costo por acceso medido, en azul, y según el lema, en verde](por_acceso_real_vs_lema.png)

La azul se aplana junto a 4.4. La verde sube de 20.93 a 50.83. La distancia entre las dos es la sobreestimación del lema, vista en cada acceso y no solo en el total.

**La razón contra \(\log_2 n\).** El mismo script dibuja la razón cota/medido. El eje horizontal es el \(\log_2 n\) de cada fila y el vertical es la razón. Son los once pares \((6.64,\ 5.03),\ (7.64,\ 5.70),\ \ldots,\ (16.61,\ 11.51)\). Cada par es un punto, con el rótulo de ese n arriba o abajo para que no se tapen. `numpy.polyfit` ajusta la recta \(y = m \log_2 n + b\). El \(R^2\) es el cuadrado de la correlación entre \(\log_2 n\) y la razón. La figura se guarda en `razon_cota_medido.png`.

La razón es el cociente de las dos columnas de costo total:

$$\text{razón} = \frac{\text{cota del lema}}{\text{rotaciones medidas}}.$$

Para n = 100 es \(2\,093.2 / 416 = 5.03\): el techo vale cinco veces el trabajo. Para n = 100 000 es \(5\,082\,892.1 / 441\,426 = 11.51\).

Si la cota fuera ajustada, cota y costo real serían del mismo orden y el cociente tendería a una constante. Los puntos se quedarían a una misma altura y la gráfica sería horizontal. Aquí el cociente es un techo \(O(n \log n)\) partido por un costo \(\Theta(n)\). La n se cancela y queda un factor \(\log_2 n\):

$$\frac{O(n \log n)}{\Theta(n)} = \Theta(\log n).$$

Por eso la recta tiene pendiente positiva y constante. Cada vez que n se duplica, \(\log_2 n\) suma 1 y la razón suma cerca de 0.65: 5.03, 5.70, 6.22, 6.86, 7.50, 8.15. Esa subida es el factor \(\log n\) que le sobra al techo.

![Razón cota/medido contra log₂ n](razon_cota_medido.png)

El ajuste que imprime el script es

$$\frac{\text{cota}}{\text{medido}} = 0.652 \cdot \log_2 n + 0.630, \qquad R^2 = 0.99930.$$

La pendiente \(m = 0.652\) es constante en todo el rango, de n = 100 a n = 100 000. La brecha no se estabiliza: sigue a \(\log_2 n\).

La pendiente recupera además el costo por acceso de la tabla. El término que manda en la cota es \(3n\log_2 n\) y el medido es \(c \cdot n\), así que

$$\frac{\text{cota}}{\text{medido}} \approx \frac{3}{c}\,\log_2 n \implies c \approx \frac{3}{0.652} \approx 4.60.$$

El 4.60 es la lectura de la recta; en la tabla el promedio ya está en 4.414 para n = 100 000. La diferencia es el \(+n\) de la cota y que c todavía sube un poco en los n chicos. Las dos cuentas apuntan a la misma constante.

**Por qué sobra.** El lema de acceso es una cota uniforme: vale para cualquier clave y cualquier estado del árbol, así que tiene que cubrir el peor acceso posible. La forma fina es \(\hat{c} \le 3(r(t) - r(x)) + 1\). Al usar \(r(x) \ge 0\) se reemplaza esa diferencia por \(\log_2 n\), y cada acceso queda presupuestado como si la clave fuera una hoja, \(3\log_2 n + 1\). Esa cuenta reparte el peor caso entre los n accesos.

En esta secuencia el peor acceso existe, y es uno solo. El primero, a la clave 1, cuesta n − 1 rotaciones. Para n = 100 son 99 de las 416 de toda la ronda. El lema igual le asigna un costo amortizado \(O(\log n)\), porque el costo amortizado es el real más el cambio de potencial: al destruir el camino, \(\Phi\) cae en \(\Theta(n)\) y esa bajada paga las n − 1 rotaciones. El potencial inicial, \(\log_2(n!)\), es el que absorbe ese pico. Lo que el lema no puede usar es que el pico no se repite. Después del splay de 1, la clave siguiente queda cerca de la raíz y su subárbol es grande, así que \(r(t) - r(x)\) baja a una constante y el costo amortizado de ese acceso ya es \(O(1)\). Los 99 accesos restantes de n = 100 cuestan 3.2 rotaciones de media. El presupuesto de \(3\log_2 n + 1\) sigue escrito en todos ellos, y por eso el techo se pasa del trabajo real por un factor \(\log n\).

## El costo no depende del árbol inicial

El teorema de acceso secuencial dice que el \(O(n)\) vale desde cualquier árbol de partida, no solo desde el camino. `diverses_splay_200.py` mide la misma secuencia, las claves 1, 2, …, n, en tres árboles iniciales, para n = 100, 200, 400, 800, 1 600 y 3 200:

- `camino(n)`, el caso de la sección anterior;
- un BST perfectamente balanceado, con la mediana como raíz en cada subárbol;
- 200 BST aleatorios por cada n, cada uno construido insertando las claves en un orden al azar.

Los 200 árboles de cada \(n\) no cambian de una corrida a otra. `diverses_splay_200.py` construye la prueba \(i\) con `random.seed(50000 + i)`. Volver a ejecutar el script devuelve la misma media. El camino no sortea.

`Max Op Rot` es el máximo de rotaciones de un solo acceso. En los aleatorios es el máximo visto entre las 200 pruebas; las rotaciones y el promedio son la media de esas 200.

| n | Árbol inicial | Rotaciones totales | Por acceso | Max Op Rot |
| --- | --- | --- | --- | --- |
| 100 | Camino | 416 | 4.16 | 99 |
|  | Balanceado | 229 | 2.29 | 6 |
|  | Aleatorios (media de 200) | 236.7 | 2.37 | 12 |
| 200 | Camino | 840 | 4.20 | 199 |
|  | Balanceado | 480 | 2.40 | 7 |
|  | Aleatorios (media de 200) | 486.8 | 2.43 | 13 |
| 400 | Camino | 1 732 | 4.33 | 399 |
|  | Balanceado | 983 | 2.46 | 8 |
|  | Aleatorios (media de 200) | 995.3 | 2.49 | 14 |
| 800 | Camino | 3 490 | 4.36 | 799 |
|  | Balanceado | 1 992 | 2.49 | 9 |
|  | Aleatorios (media de 200) | 2 014.0 | 2.52 | 16 |
| 1 600 | Camino | 7 024 | 4.39 | 1 599 |
|  | Balanceado | 4 011 | 2.51 | 10 |
|  | Aleatorios (media de 200) | 4 054.6 | 2.53 | 15 |
| 3 200 | Camino | 14 100 | 4.41 | 3 199 |
|  | Balanceado | 8 058 | 2.52 | 11 |
|  | Aleatorios (media de 200) | 8 138.9 | 2.54 | 19 |

1. **En los tres arranques el total es lineal en n.** En el camino el promedio se queda junto a 4.4 rotaciones por acceso. En el balanceado va de 2.29 a 2.52, y en los aleatorios de 2.37 a 2.54. El \(O(n)\) del teorema se ve en los tres: el costo por acceso es una constante, y el total es esa constante por n.

2. **Balanceado y aleatorio cuestan casi lo mismo.** Para n = 3 200 son 8 058 rotaciones partiendo del árbol balanceado y 8 138.9 de media en los aleatorios, las dos cerca de \(2.5n\). Empezar ya equilibrado no cambia el orden del costo de esta secuencia.

3. **El acceso más caro.** En el camino ese máximo es n − 1 (99, 199, …, 3 199): es el primer acceso, el de la clave 1, que está al fondo. En el balanceado el máximo es 6, 7, 8, 9, 10 y 11, del orden de \(\log_2 n\). En los aleatorios el mayor acceso observado sube de 12 a 19. El pico de tamaño n aparece en el camino. En las otras dos familias cada acceso se queda chico, y el total sigue siendo \(\Theta(n)\) porque hay n accesos.



Lo que de verdad ocurre tiene nombre y teorema: el **teorema del acceso secuencial**, demostrado por Tarjan en 1985, dice que acceder a 1, 2, …, n en orden en un splay tree cuesta \(O(n)\) desde cualquier árbol inicial. No se deduce del lema de acceso; hace falta otro análisis, con otro potencial. El lema de acceso sí es ajustado en otros casos: con accesos aleatorios uniformes la cota \(3\log_2 n + 1\) y el costo real están a una constante.
