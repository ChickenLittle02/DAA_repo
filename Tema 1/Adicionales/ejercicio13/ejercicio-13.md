# Ejercicio 13 — Splay sobre un camino, accediendo en orden

★★ · Conferencia 4.

## Enunciado

En un splay tree que empieza como un **camino de n nodos** se accede a las claves 1, 2, …, n en ese orden. Acota el costo total con el lema de acceso y la cuenta de la sección 5 de la conferencia 4, compáralo con lo que mide la sección 6, y responde si la cota es ajustada.


Solución:

 El árbol inicial es `camino(n)`: raíz n, y cada clave k es el hijo izquierdo de k + 1. La clave k está a profundidad n − k. Se accede a 1, 2, …, n en ese orden, haciendo splay de cada una. Costo real cᵢ = número de rotaciones del i-ésimo splay.
![Camino(n)](camino_n.jpeg)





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





3. **Costo Real Total mediante la "cuenta de la sección 5":**
Usando la relación $\sum c_i = \sum \hat{c}_i + \Phi_0 - \Phi_n$ (y teniendo en cuenta que $\Phi_n \ge 0$):



$$\text{Costo total} \le n(3 \log_2 n + 1) + \Phi_0 = 3n \log_2 n + n + \Theta(n \log n) = \Theta(n \log n)$$






Es decir, la cota teórica general obtenida con el lema de acceso arroja un costo total de **$O(n \log n)$** (un promedio de $O(\log n)$ por acceso).

Para comprobar el funcionamiento del splay tree en el caso específico de extracción de los n componentes en orden y ver su complejidad real, se ejecutó el script `splays_grafica.py` que realiza el splay sobre un árbol con la forma `camino(n)` y accede a las claves 1, 2, …, n, para cada n desde 100 hasta 100 000. 
En cada corrida anota el costo real y lo pone al lado de la cota. La cota de la tabla no sale de contar rotaciones: es la fórmula del lema de acceso, sumada sobre los n accesos. Como cada acceso cumple \(\hat{c} \le 3\log_2 n + 1\), la suma cumple

$$\sum_{i=1}^{n} \hat{c}_i \le n(3\log_2 n + 1).$$

Ese número, \(n(3\log_2 n + 1)\), es la columna *cota del lema*. En la tabla rotaciones(total) represena el número real de rotaciones hechas al acceder al splay desde 1 a n. Por acceso representa el promedio de operaciones por acceso. La razón es el cociente de la cota del lema y las rotaciones totales, y dice cuántas veces la cota se pasa del trabajo real.

| n | \(\log_2 n\) | rotaciones (total) | por acceso | cota del lema | razón cota/medido | Φ inicial | Φ final |
|---|---|---|---|---|---|---|---|
| 100 | 6.64 | 416 | 4.16 | 2 093.2 | 5.03 | 524.8 | 524.8 |
| 200 | 7.64 | 840 | 4.20 | 4 786.3 | 5.70 | 1 245.4 | 1 245.4 |
| 400 | 8.64 | 1 732 | 4.33 | 10 772.6 | 6.22 | 2 886.1 | 2 886.1 |
| 800 | 9.64 | 3 490 | 4.36 | 23 945.3 | 6.86 | 6 567.1 | 6 567.1 |
| 1 600 | 10.64 | 7 024 | 4.39 | 52 690.5 | 7.50 | 14 728.5 | 14 728.5 |
| 3 200 | 11.64 | 14 100 | 4.41 | 114 981.0 | 8.15 | 32 650.9 | 32 650.9 |
| 6 400 | 12.64 | 28 216 | 4.41 | 249 162.0 | 8.83 | 71 695.1 | 71 695.1 |
| 12 500 | 13.61 | 55 152 | 4.41 | 522 861.5 | 9.48 | 152 094.9 | 152 094.9 |
| 25 000 | 14.61 | 110 310 | 4.41 | 1 120 723.0 | 10.16 | 329 182.3 | 329 182.3 |
| 50 000 | 15.61 | 220 688 | 4.41 | 2 391 446.1 | 10.84 | 708 356.4 | 708 356.4 |
| 100 000 | 16.61 | 441 426 | 4.41 | 5 082 892.1 | 11.51 | 1 516 704.2 | 1 516 704.2 |



 Como se puede ver en la tabla mientras los valores de tamaño de entrada del árbol se mantienen creciendo desde 100 hasta 100000, el costo promedio por acceso al árbol sin importar su tamaño se mantiene constante, pasa de 4.16 hasta casi mantenerse en 4.41 para árboles en forma de camino de más de 3200 elementos.

ARREGLAR: Agregar al script la columna de costo por acceso segun lema donde se divida cota del lema / n. para que se vean los valores segun el costo del lema y se pueda ver como para este caso el lema sobre estima, y si es posible poner en una grafica el eje x los valores n de 100 hasta 100000 que se usan en la grafica,y en el otro eje una grafica de puntos unidos por una linea, donde se pongan en color azul los puntos de por acceso, y en color verde los puntos de por acceso segun el lema.
Arreglar: quitar de la tabla lo de pontencial final e inicial y poner log2n al lado de razon cota/medido

  y por eso el total es \(\Theta(n)\).** Por acceso  mientras n se multiplica por 1 000 y \(\log_2 n\) pasa de 6.64 a 16.61. Un promedio que se estabiliza en una constante c, repetido n veces, da un total \(c \cdot n\). Se ve al duplicar n: las rotaciones también se duplican, 110 310, 220 688 y 441 426 al pasar de 25 000 a 50 000 y a 100 000. Para n = 100 000 el promedio es \(441\,426 / 100\,000 = 4.414\) rotaciones por acceso. La cota de al lado crece más rápido, porque lleva el \(\log_2 n\) dentro: es \(\Theta(n \log n)\). Que la cota diga \(O(n \log n)\) y la medición diga \(\Theta(n)\) es compatible: \(O(n \log n)\) es un techo, y el costo real cabe debajo de ese techo con holgura.




**La gráfica.** Con la misma tabla, `splays_grafica.py` dibuja la razón contra \(\log_2 n\). El código hace esto:


1. El eje horizontal es el \(\log_2 n\) de cada fila y el vertical es la razón cota/medido. Son los once pares \((6.64,\ 5.03),\ (7.64,\ 5.70),\ \ldots,\ (16.61,\ 11.51)\).
2. Cada par se dibuja como un punto, y encima o debajo del punto, alternando para que no se tapen, va el rótulo de ese n: n=100, n=200, …, n=100 000.
3. `numpy.polyfit` ajusta la recta de mínimos cuadrados \(y = m \log_2 n + b\). El \(R^2\) es el cuadrado de la correlación entre \(\log_2 n\) y la razón.
4. La figura se guarda en `razon_cota_medido.png`.


Una cota ajustada, del mismo orden que el costo real, dejaría la razón tendiendo a una constante: la gráfica sería horizontal. Una recta de pendiente constante y positiva dice que la holgura crece justo como \(\log_2 n\), que es el factor que separa \(O(n \log n)\) de \(\Theta(n)\).


DUDA: POR QUE Una cota ajustada, del mismo orden que el costo real, dejaría la razón tendiendo a una constante: la gráfica sería horizontal.??
POR QUE Una recta de pendiente constante y positiva dice que la holgura crece justo como \(\log_2 n\), que es el factor que separa \(O(n \log n)\) de \(\Theta(n)\).??

![Razón cota/medido contra log₂ n](razon_cota_medido.png)

El ajuste que imprime el script es

$$\frac{\text{cota}}{\text{medido}} = 0.652 \cdot \log_2 n + 0.630, \qquad R^2 = 0.99930.$$

La pendiente \(m = 0.652\) es constante en todo el rango, de n = 100 a n = 100 000. Para n = 100 la cota vale 2 093.2 frente a 416 rotaciones (razón 5.03); para n = 100 000 vale 5 082 892.1 frente a 441 426 (razón 11.51). La brecha no se estabiliza: sigue a \(\log_2 n\).

La pendiente recupera además el costo por acceso de la tabla. El término que manda en la cota es \(3n\log_2 n\) y el medido es \(c \cdot n\), así que

$$\frac{\text{cota}}{\text{medido}} \approx \frac{3}{c}\,\log_2 n \implies c \approx \frac{3}{0.652} \approx 4.60.$$

El 4.60 es la lectura de la recta; en la tabla el promedio ya está en 4.414 para n = 100 000. La diferencia es el \(+n\) de la cota y que c todavía sube un poco en los n chicos. Las dos cuentas apuntan a la misma constante.

**Por qué sobra, con precisión.** El lema de acceso es una cota **uniforme**: vale para cualquier clave, en cualquier estado del árbol, y por eso tiene que cubrir el peor acceso posible. Y ese peor acceso existe de verdad en esta secuencia: el primero, a la clave 1, cuesta n − 1 rotaciones, que para n = 100 son 99 de las 416 de toda la ronda. Lo que el lema no puede saber es que ese acceso es el único caro: al hacer splay de 1 el camino se parte aproximadamente por la mitad y la clave 2 queda cerca de la raíz, de modo que los 99 accesos restantes cuestan 3.2 rotaciones de media. La cota, que reparte el peor caso uniformemente entre los n accesos, se pasa por un factor log n.


DUDA: QUE SIGNIFICA AQUI La cota, que reparte el peor caso uniformemente entre los n accesos, se pasa por un factor log n.??






## El costo no depende del árbol inicial

El teorema de acceso secuencial dice que el \(O(n)\) vale desde cualquier árbol de partida, no solo desde el camino. `diverses_splay_200.py` mide la misma secuencia, las claves 1, 2, …, n, en tres árboles iniciales, para n = 100, 200, 400, 800, 1 600 y 3 200:

- `camino(n)`, el caso de la sección anterior;
- un BST perfectamente balanceado, con la mediana como raíz en cada subárbol;
- 200 BST aleatorios por cada n, cada uno construido insertando las claves en un orden al azar.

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
