# Ejercicio 13 — Splay sobre un camino, accediendo en orden

★★ · Conferencia 4.

## Enunciado

En un splay tree que empieza como un **camino de n nodos** se accede a las claves 1, 2, …, n en ese orden. Acota el costo total con el lema de acceso y la cuenta de la sección 5 de la conferencia 4, compáralo con lo que mide la sección 6, y responde si la cota es ajustada.


Duda aquí: Qué es el lema de acceso y qué es lo que dice, cual es la cuenta de la sección 5 de la conferencia 4, qué es lo que mide la sección 6?? como se puede comparar y que significa decir si la cota es ajustada??




*Interpretación.* El PDF deja en blanco el tamaño y la secuencia; los leo como **n nodos** y las claves **1, 2, …, n**, que es `camino(n)` de la conferencia (raíz n, cada clave k es el hijo izquierdo de k+1) y la secuencia que la sección 6 usa para medir. El costo de un acceso es el **número de rotaciones** del splay.

## Preguntas que deberías poder responder

**P1.** ¿Cuál es el potencial del splay tree y cuánto vale en un camino de n nodos?

**R1.** Φ = Σ_v r(v), con r(v) = log₂ s(v) y s(v) el tamaño del subárbol de v. En un camino los tamaños son 1, 2, …, n, así que Φ = Σ log₂ i = **log₂(n!) ≈ n log₂ n − 1.44n**, que es el máximo posible: el camino es el árbol más endeudado.

**P2.** ¿Qué dice exactamente el lema de acceso?

**R2.** Que el costo amortizado de hacer splay de x en un árbol de raíz t es a lo sumo **3(r(t) − r(x)) + 1**. Como r(t) = log₂ n y r(x) ≥ 0, cada acceso cuesta a lo sumo 3 log₂ n + 1 amortizado.

**P3.** ¿Qué paso del telescopio hay que pagar aparte aquí, y por qué?

**R3.** Que Φ(D₀) ≠ 0: el árbol inicial ya viene con una deuda de log₂(n!). Como Σcᵢ = Σaᵢ + Φ(D₀) − Φ(D_m), esa deuda inicial se suma a la cota una sola vez. Es el caso que la sección 5 resuelve "pagando aparte".

**P4.** ¿Qué cota total sale de juntar las dos cosas?

**R4.** n·(3 log₂ n + 1) + log₂(n!) − Φ(D_m) ≤ 3n log₂ n + n + n log₂ n = **O(n log n)**.

**P5.** ¿Qué mide la sección 6 sobre esta misma secuencia?

**R5.** Unas 4.2 rotaciones por acceso para n = 100, 200, 400 y 800, sin crecer con n, mientras que log₂ n va de 6.6 a 9.6. Es decir, un costo total **Θ(n)**, no Θ(n log n).

**P6.** ¿Por qué el lema no puede ver eso?

**R6.** Porque es una cota por acceso que vale para **cualquier** clave y cualquier estado, y hay accesos sueltos que de verdad cuestan Θ(n) (el primero, al fondo del camino). Lo que el lema no captura es que esta secuencia concreta es benigna: cada acceso deja el árbol preparado para el siguiente.

## Cómo encajan

El lema de acceso se aplica mecánicamente y da O(n log n), con la particularidad de que hay que acordarse del potencial inicial del camino (P1, P3), que no es cero y aporta otro n log₂ n. La medición de la sección 6 da Θ(n), un factor log n menos. Las dos cosas son verdaderas: la cota es correcta y no es ajustada. La razón es la de P6, y conviene nombrarla con precisión, porque la tentación es decir "el lema está flojo" cuando lo que pasa es que esta secuencia es un caso fácil que el lema, por ser uniforme, no distingue.

## Solución



de las preguntas antes de la solución tengo dudas en por qué las mediciones dan **R5.** Unas 4.2 rotaciones por acceso para n = 100, 200, 400 y 800, sin crecer con n, mientras que log₂ n va de 6.6 a 9.6. Es decir, un costo total **Θ(n)**, no Θ(n log n).
Por que el costo total del que hablan es de O(n)??



**P6.** ¿Por qué el lema no puede ver eso?

**R6.** Porque es una cota por acceso que vale para **cualquier** clave y cualquier estado, y hay accesos sueltos que de verdad cuestan Θ(n) (el primero, al fondo del camino). Lo que el lema no captura es que esta secuencia concreta es benigna: cada acceso deja el árbol preparado para el siguiente.

de esta pregunta también tengo dudas, qué es lo que el lema no puede ver?? por qué dices que hay accesos sueltos que cuestan Θ(n)  y que esos el lema si los coge, cual es la cota de acceso que da el lema y por que es mayor que la que se ve en estos casos??

## 1. ¿Qué es el Lema de Acceso y qué dice?

El **Lema de Acceso** (enunciado por Sleator y Tarjan) establece una cota superior para el **costo amortizado** de la operación de reorganización (*splay*) sobre un nodo en un Splay Tree.

### Conceptos previos

Para cada nodo $x$ del árbol:

* **$s(x)$ (tamaño):** número de nodos en el subárbol que tiene a $x$ por raíz (incluyendo a $x$).


* **$r(x) = \log_2 s(x)$ (rango):** el logaritmo en base 2 del tamaño del subárbol de $x$.


* **$\Phi = \sum_{x} r(x)$ (potencial):** la función de potencial del árbol es la suma de los rangos de todos sus nodos.



### Enunciado del Lema

Si $t$ es la raíz del árbol y $x$ es el nodo al que se accede y sobre el cual se realiza la operación *splay*, el costo amortizado $\hat{c}$ de la operación está acotado por:

$$\hat{c} \le 3(r(t) - r(x)) + 1 = O(\log n)$$



Puesto que $s(t) = n \implies r(t) = \log_2 n$, y $r(x) \ge 0$ (ya que $s(x) \ge 1$), el costo amortizado por acceso siempre es $O(\log n)$. Para una secuencia de $m$ accesos sobre un árbol inicial de $n$ nodos, el costo real total $\sum c_i$ cumple:

$$\sum_{i=1}^{m} c_i \le \sum_{i=1}^{m} \hat{c}_i + (\Phi_0 - \Phi_m) \le m(3\log_2 n + 1) + \Phi_0$$



## 2. ¿Cuál es la cuenta de la sección 5?

La cuenta a la que hace referencia el ejercicio es el cálculo formal de la cota global agregando el potencial inicial $\Phi_0$.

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

---



**Montaje.** El árbol inicial es `camino(n)`: raíz n, y cada clave k es el hijo izquierdo de k + 1. La clave k está a profundidad n − k. Se accede a 1, 2, …, n en ese orden, haciendo splay de cada una. Costo real cᵢ = número de rotaciones del i-ésimo splay.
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

**La medición.** Ejecutando el splay de la sección 5 sobre `camino(n)` y accediendo a 1, …, n:
el script de ejecucion está en splay_in_order.py
| n | rotaciones (total) | por acceso | cota del lema | razón cota/medido | Φ inicial | Φ final |
|---|---|---|---|---|---|---|
| 100 | 416 | 4.16 | 2 093 | 5.0 | 524.8 | 524.8 |
| 200 | 840 | 4.20 | 4 786 | 5.7 | 1 245.4 | 1 245.4 |
| 400 | 1 732 | 4.33 | 10 773 | 6.2 | 2 886.1 | 2 886.1 |
| 800 | 3 490 | 4.36 | 23 945 | 6.9 | 6 567.1 | 6 567.1 |
| 1 600 | 7 024 | 4.39 | 52 691 | 7.5 | 14 728.5 | 14 728.5 |
| 3 200 | 14 100 | 4.41 | 114 981 | 8.2 | 32 650.9 | 32 650.9 |


me queda la duda de donde se calcula la cota del lema?? como se sabe cual es el valor de esa cota del lema para cada n??


(Las cuatro primeras filas reproducen la tabla de la sección 6: 4.2, 4.2, 4.3, 4.4.)

Dos lecturas de la tabla:

1. **El costo por acceso no crece con n.** Va de 4.16 a 4.41 mientras n se multiplica por 32 y log₂ n pasa de 6.6 a 11.6. El costo total es Θ(n).   

Duda: aquí por qué si el costo por acceso no crece con n para este caso significa que el costo total es Θ(n)?? quien es el costo total?? y por que este analisis Va de 4.16 a 4.41 mientras n se multiplica por 32 y log₂ n pasa de 6.6 a 11.6. implica que el costo total tenga ese valor y no el dicho por la cota??

2. **Φ final = Φ inicial, exactamente.** Y no por casualidad: al terminar la ronda el árbol vuelve a ser **literalmente `camino(n)`**, el mismo árbol de partida, verificado comparando la forma nodo por nodo. Por eso repetir la ronda cuesta exactamente lo mismo, igual que con subir a la raíz: medido para tres rondas seguidas, 4.16 / 4.16 / 4.16 con n = 100, 4.33 / 4.33 / 4.33 con n = 400 y 4.39 / 4.39 / 4.39 con n = 1 600. La diferencia entre las dos heurísticas no es que una converja a un árbol bueno, es cuánto cuesta cada vuelta del ciclo.

**¿Es ajustada la cota? No.** La cota es O(n log n) y el costo real es Θ(n): sobra un factor log n, y la columna "razón cota/medido" lo confirma creciendo como log n (5.0, 5.7, 6.2, 6.9, 7.5, 8.2 mientras n va de 100 a 3 200).

duda: Por  qué La cota es O(n log n) y el costo real es Θ(n)?? y por qué la columna razón cota/medido lo confirma?? que es lo que muestra la razon cota/medido, si es posible dime para esos casos de la tabla cual es la cota y qué es lo medido?? 

**Por qué sobra, con precisión.** El lema de acceso es una cota **uniforme**: vale para cualquier clave, en cualquier estado del árbol, y por eso tiene que cubrir el peor acceso posible. Y ese peor acceso existe de verdad en esta secuencia: el primero, a la clave 1, cuesta n − 1 rotaciones, que para n = 100 son 99 de las 416 de toda la ronda. Lo que el lema no puede saber es que ese acceso es el único caro: al hacer splay de 1 el camino se parte aproximadamente por la mitad y la clave 2 queda cerca de la raíz, de modo que los 99 accesos restantes cuestan 3.2 rotaciones de media. La cota, que reparte el peor caso uniformemente entre los n accesos, se pasa por un factor log n.

Lo que de verdad ocurre tiene nombre y teorema: la **conjetura del acceso secuencial**, demostrada por Tarjan en 1985, dice que acceder a 1, 2, …, n en orden en un splay tree cuesta O(n) **desde cualquier árbol inicial**. No se deduce del lema de acceso; hace falta otro análisis, con otro potencial. El lema de acceso sí es ajustado en otros casos: con accesos aleatorios uniformes la cota 3 log₂ n + 1 y el costo real están a una constante.


**Conclusión.** El lema de acceso más el potencial inicial del camino dan O(n log n) para esta secuencia. La medición da Θ(n), con ≈ 4.4 rotaciones por acceso y Φ volviendo exactamente a su valor inicial al cerrar la ronda. La cota es correcta y **no es ajustada**, y la causa es estructural: es una garantía por acceso, y esta secuencia es buena por razones que solo se ven mirando la secuencia entera.

## Para complementar después

- Graficar la razón cota/medido contra log₂ n para n hasta 10⁵ y verificar que la recta tiene pendiente constante, que es la forma de medir que lo que sobra es exactamente un factor logarítmico.


---

### Verificación experimental del factor logarítmico sobrante

Para evaluar qué tan ajustada es la cota teórica proporcionada por el Lema de Acceso ($O(n \log n)$) frente al comportamiento real del algoritmo al acceder secuencialmente a las claves $1, 2, \dots, n$ sobre el árbol inicial `camino(n)`, se ejecutó la simulación hasta $n = 10^5$. En cada instancia se registró el número total de rotaciones efectuadas (*Medido*), la cota superior teórica $n(3\log_2 n + 1)$ (*Cota Lema*) y el cociente entre ambas magnitudes (*Razón*).

ARREGLAR: aqui hay que agregar un análisis que diga como se realiza la grafica en el código

| $n$ | $\log_2 n$ | Medido (rotaciones) | Cota del Lema | Razón (Cota / Medido) |
| --- | --- | --- | --- | --- |
| 100 | 6.64 | 416 | 2 093.2 | 5.03 |
| 200 | 7.64 | 840 | 4 786.3 | 5.70 |
| 400 | 8.64 | 1 732 | 10 772.6 | 6.22 |
| 800 | 9.64 | 3 490 | 23 945.3 | 6.86 |
| 1 600 | 10.64 | 7 024 | 52 690.5 | 7.50 |
| 3 200 | 11.64 | 14 100 | 114 981.0 | 8.15 |
| 6 400 | 12.64 | 28 216 | 249 162.0 | 8.83 |
| 12 500 | 13.61 | 55 152 | 522 861.5 | 9.48 |
| 25 000 | 14.61 | 110 310 | 1 120 723.0 | 10.16 |
| 50 000 | 15.61 | 220 688 | 2 391 446.1 | 10.84 |
| 100 000 | 16.61 | 441 426 | 5 082 892.1 | 11.51 |


![Grafica razón (cota/medido)](razon_cota_medido.png)


ARREGLAR: QUISIERA QUE LA GRAFICA ME PUSIERA EN CADA PUNTO EL VALOR DE N QUE ANALIZA, NO SOLO ME PONGA N=100, N=3200, N=100000, ME LOS PONGA TODOS

AGREGA QUE LA TABLA PONGA TAMBIEN EL POTENCIAL INICIAL Y EL POTENCIAL FINAL, Y EL promedio por acceso, como mismo tiene la tabla inicial, entonces este analisis conjunto que termina con la gráfica lo vamos a poner sustituyendo el analisis que hay de la tabla anterior a esta

#### Análisis de los resultados

1. **Linealidad perfecta frente a $\log_2 n$ ($R^2 = 0.99930$):**
Al graficar la razón $\frac{\text{Cota}}{\text{Medido}}$ contra $\log_2 n$, los puntos experimentales se alinean sobre una recta con un coeficiente de determinación de **$R^2 = 0.99930$** y una ecuación de ajuste:



$$\frac{\text{Cota}}{\text{Medido}} = 0.652 \cdot \log_2 n + 0.630 \text{[cite: 2]}$$



Que la pendiente sea estrictamente constante ($m = 0.652$) demuestra empíricamente que el cociente entre la cota teórica y el costo real crece de forma proporcional a $\log_2 n$. Si la cota del lema fuera ajustada ($\Theta$), esta gráfica habría sido una línea horizontal (pendiente $0$).


2. **Confirmación de que el costo real es $\Theta(n)$:**
En la tabla se observa que al duplicar el tamaño de entrada (por ejemplo, de $n = 25\,000$ a $50\,000$ y a $100\,000$), el total de rotaciones medidas también se duplica exactamente ($110\,310 \to 220\,688 \to 441\,426$), manteniendo un costo promedio constante de **$\approx 4.414$ rotaciones por acceso**. Matemáticamente, la pendiente obtenida en la regresión confirma esta constante asintótica:

$$m \approx \frac{3}{\text{costo por acceso}} \implies \text{costo por acceso} \approx \frac{3}{0.652} \approx 4.60 \text{ (convergiendo a } 4.414 \text{ para } n \text{ grande)}$$


3. **Magnitud de la sobreestimación:**
Mientras que para $n = 100$ la cota del lema sobreestima el trabajo real por un factor de **$5.03$**, para $n = 100\,000$ la brecha aumenta hasta un factor de **$11.51$** ($5\,082\,892$ rotaciones predichas frente a $441\,426$ reales). Esto corrobora que el Lema de Acceso, al acotar cada operación de manera individual bajo el peor caso posible, pierde de vista la sinergia global del recorrido secuencial (conocida como el *Teorema del Acceso Secuencial*), dejando exactamente un factor $\log_2 n$ de holgura entre la cota superior $O(n \log n)$ y la complejidad real $\Theta(n)$.







- Medir el costo de la misma secuencia desde un árbol inicial **balanceado** y desde uno aleatorio, para comprobar que el O(n) del teorema de acceso secuencial no depende del árbol de partida.



Independencia del Estado Inicial en el Splay TreeEl análisis amortizado del Lema de Acceso garantiza que la complejidad global de una secuencia estricta de accesos de $1$ a $n$ es de $O(n)$, independientemente de la topología o configuración inicial de la estructura. Para comprobar empíricamente esta propiedad, el siguiente script evalúa el rendimiento del árbol splay bajo tres escenarios estructurales de partida: un árbol degenerado (lineal), un árbol perfectamente balanceado, y un conjunto de 200 árboles iniciales aleatorios distintos por cada tamaño $n$ ($100, 200, 400, 800, 1600, 3200$). Mediante el cálculo del costo promedio y el análisis de máximos, se demuestra que el comportamiento eficiente de $O(1)$ amortizado por acceso se mantiene robusto y constante ante cualquier desorganización inicial.

la ejecucion se realiza en diverses_splay_200.py



Para comprobar empíricamente que el costo del acceso secuencial en un Splay Tree es $O(n)$ independientemente de la forma o el estado inicial del árbol, necesitamos simular tres escenarios estructurales de partida con el mismo tamaño $n$:El árbol degenerado lineal ($camino(n)$): El peor caso clásico (analizado en la sección anterior).Un árbol perfectamente balanceado: Un árbol de búsqueda binaria (BST) balanceado de manera óptima (como un árbol AVL o de tipo heap/perfectamente equilibrado).Múltiples árboles aleatorios (varios árboles distintos): Árboles generados insertando claves en órdenes aleatorios diferentes (o permutaciones iniciales distintas), para demostrar que la cota y el comportamiento lineal ($O(1)$ amortizado por acceso) se mantienen estables sin importar cuán desorganizado o aleatorio sea el árbol de inicio.


Aquí tienes la tabla formateada en Markdown con los resultados exactos de tu ejecución, junto con un análisis técnico listo para incluir en tu documento.

---

### Resultados del Experimento

| n | Tipo de Árbol Inicial | Rotaciones Totales | Por Acceso | Max Op Rot |
| --- | --- | --- | --- | --- |
| **100** | Degenerado (*camino*) | 416.0 | 4.16 | 99 |
|  | Balanceado Óptimo | 229.0 | 2.29 | 6 |
|  | Aleatorios Promedio (200 pruebas) | 236.7 | 2.37 | 12 |
| **200** | Degenerado (*camino*) | 840.0 | 4.20 | 199 |
|  | Balanceado Óptimo | 480.0 | 2.40 | 7 |
|  | Aleatorios Promedio (200 pruebas) | 486.8 | 2.43 | 13 |
| **400** | Degenerado (*camino*) | 1732.0 | 4.33 | 399 |
|  | Balanceado Óptimo | 983.0 | 2.46 | 8 |
|  | Aleatorios Promedio (200 pruebas) | 995.3 | 2.49 | 14 |
| **800** | Degenerado (*camino*) | 3490.0 | 4.36 | 799 |
|  | Balanceado Óptimo | 1992.0 | 2.49 | 9 |
|  | Aleatorios Promedio (200 pruebas) | 2014.0 | 2.52 | 16 |
| **1600** | Degenerado (*camino*) | 7024.0 | 4.39 | 1599 |
|  | Balanceado Óptimo | 4011.0 | 2.51 | 10 |
|  | Aleatorios Promedio (200 pruebas) | 4054.6 | 2.53 | 15 |
| **3200** | Degenerado (*camino*) | 14100.0 | 4.41 | 3199 |
|  | Balanceado Óptimo | 8058.0 | 2.52 | 11 |
|  | Aleatorios Promedio (200 pruebas) | 8138.9 | 2.54 | 19 |

---

### Análisis de Resultados

Los datos empíricos obtenidos de la ejecución validan de manera contundente las propiedades de optimalidad y el Teorema de Acceso Secuencial de los Árboles Splay:

1. **Independencia de la Topología Inicial ($O(n)$ Global):**
Independientemente de si el árbol de partida es completamente lineal (peor caso teórico con un costo total cercano a $4.4n$ rotaciones) o si parte de un árbol perfectamente balanceado o desordenado al azar, la secuencia completa de accesos de $1$ a $n$ requiere un número de rotaciones estrictamente lineal respecto al tamaño $n$. El costo promedio por acceso se estabiliza en un valor constante muy bajo ($2.2$ a $2.5$ rotaciones por acceso en árboles balanceados/aleatorios y $\approx 4.2$ en el degenerado).
2. **Comportamiento del Árbol Balanceado vs. Aleatorios:**
Los resultados muestran una equivalencia práctica casi perfecta entre partir de un árbol óptimamente balanceado y partir de árboles generados mediante inserciones aleatorias. En ambos casos, el costo total por los $n$ accesos ronda las $\approx 2.5n$ rotaciones, confirmando que la estructura se adapta rápidamente optimizando las rutas de acceso sin importar su estado inicial.
3. **Análisis de la Operación Máxima (`Max Op Rot`):**
* En el **caso degenerado**, el costo máximo de una sola operación de *splay* escala linealmente con $n$ (alcanzando hasta $n-1$ rotaciones, como se ve con $n=3200$ donde una operación realiza $3199$ rotaciones al desplegar el nodo $n$ desde el fondo absoluto).
* En contraste, para los árboles **balanceados y aleatorios**, el valor de `Max Op Rot` permanece extremadamente acotado y crece de forma logarítmica o sublineal (pasando apenas de $6$ rotaciones para $n=100$ a un máximo global de $19$ rotaciones para $n=3200$). Esto demuestra que los picos de costo alto ocurren únicamente al desenterrar elementos profundos en configuraciones lineales extremas, mientras que en topologías equilibradas o mixtas la estructura amortiza el costo de manera uniforme y eficiente.
