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

(Las cuatro primeras filas reproducen la tabla de la sección 6: 4.2, 4.2, 4.3, 4.4.)

Dos lecturas de la tabla:

1. **El costo por acceso no crece con n.** Va de 4.16 a 4.41 mientras n se multiplica por 32 y log₂ n pasa de 6.6 a 11.6. El costo total es Θ(n).   

Duda: aquí por qué si el costo por acceso no crece con n para este caso significa que el costo total es Θ(n)?? quien es el costo total?? y por que este analisis Va de 4.16 a 4.41 mientras n se multiplica por 32 y log₂ n pasa de 6.6 a 11.6. implica que el costo total tenga ese valor y no el dicho por la cota??

















### 1. ¿Quién es el "costo total"?

En el análisis de algoritmos (y específicamente en este experimento), el **costo real total** ($C_{\text{total}} = \sum_{i=1}^{n} c_i$) es la suma de los costos de todas las operaciones realizadas en la secuencia.

En la práctica de los árboles *splay*, el costo de un acceso se mide contando la **cantidad de rotaciones** que se hacen para llevar el nodo buscado hasta la raíz. Por lo tanto:

* **Costo total** = la columna **`rotaciones (total)`** (el trabajo acumulado de hacer los $n$ accesos completos).
* **Costo por acceso** = la columna **`por acceso`**, que es simplemente el promedio: $\frac{\text{rotaciones (total)}}{n}$.

---

### 2. ¿Por qué un costo por acceso constante implica que el costo total es $\Theta(n)$?

Es una relación aritmética directa entre el total y el promedio:

$$\text{Costo total} = (\text{Número de accesos}) \times (\text{Costo promedio por acceso})$$

En este experimento se hacen exactamente $m = n$ accesos (a las claves $1, 2, \dots, n$). Si el costo promedio por acceso no crece con $n$ —sino que se mantiene acotado por una constante $k$ (en este caso, alrededor de $4.41$ rotaciones)—, entonces:

$$\text{Costo total} \approx n \times 4.41 = \Theta(n)$$

Puedes comprobarlo directamente multiplicando en la tabla:

* Para $n = 100$: $100 \times 4.16 = 416$ rotaciones.
* Para $n = 3200$: $3200 \times 4.41 = 14\,112 \approx 14\,100$ rotaciones.

Como el factor que multiplica a $n$ es una constante (no depende de $n$), la función crece de manera **lineal**, es decir, $\Theta(n)$.

---

### 3. ¿Por qué el análisis de los números ($4.16 \to 4.41$) demuestra que NO sigue la cota $\Theta(n \log n)$?

Esa frase es una prueba empírica para descartar que el crecimiento sea logarítmico. El razonamiento funciona comparando cómo crecen dos columnas distintas cuando $n$ se multiplica por $32$ (de $100$ a $3200$):

1. **Si la cota del lema ($\Theta(n \log n)$) fuera ajustada para este caso:**
El costo total tendría que crecer como $n \log_2 n$, lo que significa que el **costo por acceso** debería crecer proporcionalmente a **$\log_2 n$**.
* Cuando $n = 100$, $\log_2(100) \approx 6.64$.
* Cuando $n = 3200$, $\log_2(3200) \approx 11.64$.
Si el costo por acceso dependiera de $\log_2 n$, al pasar de $n=100$ a $n=3200$ el promedio debería haberse multiplicado casi por $1.75$ (pasando de $4.16$ a unos $7.28$ accesos).


2. **Lo que realmente ocurre en la medición:**
Mientras $n$ se vuelve $32$ veces más grande y $\log_2 n$ sube casi al doble, el costo por acceso apenas se mueve de **$4.16$ a $4.41$** (se estabiliza tendiendo a un límite constante, que teóricamente para el *Sequential Access Theorem* es $\le 4.5$).

**¿Por qué falla la predicción de la cota teórica?**
Porque el Lema de Acceso general es una **cota superior pesimista** ($\le$): asume que en *cada* acceso el nodo $x$ podría tener rango $r(x) = 0$ (estar al fondo del árbol), por lo que le asigna un presupuesto de $3\log_2 n + 1$ a todos los accesos por igual.

Sin embargo, al acceder a $1, 2, \dots, n$ en orden sobre `camino(n)`, **el primer acceso (al $1$) hace todo el trabajo pesado** ($n-1$ rotaciones) y, al hacerlo, reestructura el árbol dejando las claves siguientes ($2, 3, 4\dots$) muy cerca de la raíz. Los accesos posteriores cuestan apenas unas pocas rotaciones constantes, haciendo que el promedio real sea $O(1)$ por acceso y el total $\Theta(n)$, muy por debajo del techo $O(n \log n)$ que garantizaba el lema.