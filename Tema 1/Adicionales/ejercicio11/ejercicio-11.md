# Ejercicio 11 — La mochila entera por programación dinámica: ¿es polinomial?

★★ · Conferencia 1.

## Enunciado

La mochila entera se resuelve con programación dinámica en **O(nW)**, donde W es la capacidad. Mide el tamaño de la entrada en bits, como en la sección 8 de la conferencia 1. ¿Es polinomial ese algoritmo? ¿En qué se parece a la primalidad por división?

El PDF deja la cota en blanco. La leo como **O(nW)**, que es la tabla de \(n+1\) por \(W+1\) de Estructuras de Datos.

## Solución

Hay \(n\) objetos. Cada uno trae dos números distintos: el peso \(w_i\), que es lo que ocupa, y el valor \(v_i\), que es lo que se quiere sumar. La capacidad \(W\) es el peso máximo que cabe. Se pide el mayor valor de un subconjunto cuyo peso no pase de \(W\).

Un caso chico alcanza para ver los dos papeles. Tres objetos y una mochila de 5 kg:

| Objeto | Peso \(w_i\) | Valor \(v_i\) |
|---|---|---|
| 1, un lingote | 4 | 10 |
| 2, un reloj | 2 | 20 |
| 3, un collar | 3 | 25 |

El lingote pesa 4 y vale 10. El reloj pesa 2 y vale 20. El collar pesa 3 y vale 25. Meter el lingote deja el valor en 10. El reloj y el collar pesan \(2+3=5\) y valen \(20+25=45\). El lingote con cualquiera de los otros dos se pasa de 5, así que 45 es el óptimo a mano.

La tabla hace la misma cuenta. \(T[i][c]\) es el mejor valor usando solo los primeros \(i\) objetos, con capacidad \(c\). Cada celda copia la de arriba (dejar el objeto \(i\) fuera) y, si el peso cabe, prueba meterlo:

```python
def mochila(w, v, W):
    n = len(w)
    T = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for c in range(W + 1):
            T[i][c] = T[i - 1][c]
            if w[i - 1] <= c:
                T[i][c] = max(T[i][c], T[i - 1][c - w[i - 1]] + v[i - 1])
    return T[n][W]
```

Modelo: word RAM. Leer una celda, comparar el peso y sumar el valor son O(1) operaciones sobre palabras. La fila 0 es la mochila vacía: todo cero. Las otras filas salen así.

**Fila 1, el lingote** (\(w=4\), \(v=10\)). Con \(c < 4\) no cabe y la celda se queda en 0. Con \(c=4\), \(\max(T[0][4],\, T[0][0]+10)=\max(0,10)=10\). Con \(c=5\), \(\max(0,\, T[0][1]+10)=10\).

**Fila 2, el reloj** (\(w=2\), \(v=20\)). Con \(c=0\) y \(c=1\) no cabe. Con \(c=2\), \(\max(T[1][2],\, T[1][0]+20)=\max(0,20)=20\). Con \(c=3\) sale igual, 20. Con \(c=4\), \(\max(10,\, T[1][2]+20)=\max(10,20)=20\): conviene el reloj y se deja el lingote. Con \(c=5\), \(\max(10,\, T[1][3]+20)=20\).

**Fila 3, el collar** (\(w=3\), \(v=25\)). Con \(c=2\) no cabe y queda el 20 del reloj. Con \(c=3\), \(\max(20,\, T[2][0]+25)=\max(20,25)=25\): solo el collar. Con \(c=4\), \(\max(20,\, T[2][1]+25)=25\). Con \(c=5\), \(\max(20,\, T[2][2]+25)=\max(20,45)=45\): el reloj más el collar.

| \(i \backslash c\) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 10 | 10 |
| 2 | 0 | 0 | 20 | 20 | 20 | 20 |
| 3 | 0 | 0 | 20 | 25 | 25 | 45 |

\(T[3][5]=45\), el mismo valor de la cuenta a mano. La tabla tiene \((3+1)(5+1)=24\) celdas. En general son \((n+1)(W+1)\) celdas y cada una cuesta O(1), así que el algoritmo hace **Θ(nW)** operaciones y usa Θ(nW) palabras.

**El tamaño de la entrada, en bits.** Polinomial, en la sección 8, quiere decir O(\(b^k\)) para algún \(k\) fijo, donde \(b\) es el número de bits que ocupa escribir la entrada. Hay que contar esos bits antes de mirar la tabla.

Un entero \(x \ge 1\) se escribe con \(\lfloor \log_2 x \rfloor + 1\) bits. En el ejemplo:

- los pesos: \(4\) es `100` (3 bits), \(2\) es `10` (2), \(3\) es `11` (2). Suman 7;
- los valores: \(10\) es `1010` (4), \(20\) es `10100` (5), \(25\) es `11001` (5). Suman 14;
- la capacidad: \(5\) es `101` (3 bits);
- el propio \(n=3\) es `11` (2 bits).

Los números de esta entrada ocupan \(7+14+3+2=26\) bits. Entre un número y el siguiente hace falta un separador, y son O(\(n\)) bits más. El orden de \(b\) lo dan los 26 bits de los números.

La misma suma, ya sin estos valores, es la de cualquier entrada:

$$
b = \sum_{i=1}^{n}(\lfloor \log_2 w_i \rfloor + 1)
+ \sum_{i=1}^{n}(\lfloor \log_2 v_i \rfloor + 1)
+ (\lfloor \log_2 W \rfloor + 1)
+ O(n).
$$

La primera suma son los bits de los pesos, la segunda los de los valores, el término de \(W\) es la capacidad, y el \(O(n)\) son \(n\) y los separadores. Llamo \(b_W = \lfloor \log_2 W \rfloor + 1\) a los bits de la capacidad, y \(b_V\) a los bits del mayor valor. Un objeto con \(w_i > W\) no cabe en ninguna mochila y se puede tirar antes, así que cada peso aporta a lo sumo \(b_W\) bits. Queda

$$
b = O(n \cdot b_W + n \cdot b_V), \qquad b \ge b_W.
$$

La desigualdad de la derecha es la que importa: la capacidad está escrita dentro de la entrada, así que sus bits no pueden pasar de \(b\).

Con \(b_W\) bits el mayor valor que se puede escribir es \(2^{b_W}-1\), y el menor número que ya necesita \(b_W\) bits es \(2^{b_W-1}\). Por eso el valor y la longitud se atan:

| \(W\) | Binario | \(b_W\) | Relación |
|---|---|---|---|
| 1 | `1` | 1 | \(1 = 2^1 - 1\) |
| 2 | `10` | 2 | \(2 = 2^1\) |
| 4 | `100` | 3 | \(4 = 2^2\) |
| 8 | `1000` | 4 | \(8 = 2^3\) |
| \(10^6\) | `11110100001001000000` | 20 | \(10^6 \approx 2^{20}\) |

En los dos extremos, \(2^{b_W-1} \le W \le 2^{b_W}-1\), así que

$$
W = \Theta(2^{b_W}).
$$

Sustituyo este \(W\) en el costo de la tabla. Θ(nW) cuenta celdas, y cada celda es un valor de la capacidad. Pasarlo a bits es cambiar la unidad con la que se compara el costo:

$$
\Theta(nW) = \Theta(n \cdot 2^{b_W}).
$$

Como \(b_W \le b\), eso es \(O(n \cdot 2^{b})\).

**Este algoritmo no es polinomial.** Para verlo basta dejar \(n\) quieto y agrandar \(W\). El caso más limpio es \(n=1\): un solo objeto, de peso 1 y valor 1, y capacidad \(W\).

Los bits quedan \(1 + 1 + b_W + O(1)\). El término que crece es \(b_W\), así que \(b = \Theta(b_W)\). La tabla tiene 2 filas y \(W+1\) columnas: Θ(\(W\)) celdas. Con \(W = \Theta(2^{b_W})\) y \(b = \Theta(b_W)\),

$$
\Theta(W) = \Theta(2^{b_W}) = \Theta(2^{b})
$$

operaciones. Un algoritmo polinomial cumpliría \(2^{b} = O(b^k)\) para algún \(k\) fijo, o sea \(2^{b} \le C\, b^k\) desde algún \(b\) en adelante. El cociente \(2^{b}/b^k\) no se queda acotado: al pasar de \(b\) a \(b+1\) el numerador se duplica y el denominador se multiplica por \(((b+1)/b)^k\), que tiende a 1. No hay tal \(k\). El costo de esta tabla no es polinomial en los bits de la entrada.

Las dos lecturas son la misma cuenta. Θ(nW) es un polinomio en el valor numérico de \(W\) (lineal en \(W\), veces \(n\)). Escrito con la longitud, Θ(\(n \cdot 2^{b_W}\)) es exponencial en los bits de \(W\). A un algoritmo con esa forma se le llama **pseudopolinomial**: polinomial en el valor, exponencial en la longitud binaria.

La tabla de abajo es esa separación con \(n=100\) fijo. Cada fila toma una longitud \(b_W\) y pone la capacidad más grande de esa longitud, \(W = 2^{b_W}-1\). Supongo que los 100 pesos y los 100 valores también se escriben con \(b_W\) bits cada uno. Entonces

$$
b = 100\, b_W + 100\, b_W + b_W = 201\, b_W.
$$

Los valores entran en \(b\), porque hay que escribirlos en la entrada. No entran en el número de celdas: la tabla tiene una columna por cada capacidad de 0 a \(W\), y dentro de la celda \(v_i\) es solo el número que se suma. La columna \(nW\) es ese número de celdas, \(100 \cdot W\). La columna \(b^3\) es un polinomio concreto en el tamaño de la entrada, para ver a partir de qué fila el costo de la tabla se le va encima.

| \(b_W\) | \(W = 2^{b_W}-1\) | \(b = 201\, b_W\) | \(nW\) | \(b^3\) |
|---|---|---|---|---|
| 10 | 1 023 | 2 010 | \(1.02 \times 10^{5}\) | \(8.12 \times 10^{9}\) |
| 20 | 1 048 575 | 4 020 | \(1.05 \times 10^{8}\) | \(6.50 \times 10^{10}\) |
| 30 | \(1.07 \times 10^{9}\) | 6 030 | \(1.07 \times 10^{11}\) | \(2.19 \times 10^{11}\) |
| 40 | \(1.10 \times 10^{12}\) | 8 040 | \(1.10 \times 10^{14}\) | \(5.20 \times 10^{11}\) |
| 60 | \(1.15 \times 10^{18}\) | 12 060 | \(1.15 \times 10^{20}\) | \(1.75 \times 10^{12}\) |

De 10 a 60 bits la entrada pasa de 2 010 a 12 060 bits, un factor 6. El trabajo pasa de unas \(10^5\) celdas a \(10^{20}\). Con 30 bits \(nW\) todavía está debajo de \(b^3\). Con 40 bits ya lo supera, y con 60 la entrada son unos 1 500 bytes y la tabla pide del orden de \(10^{20}\) operaciones.

**Cuándo el mismo algoritmo sí es polinomial.** Si en la familia de instancias la capacidad cumple \(W = O(n^k)\) para un \(k\) fijo, entonces \(b_W = O(\log n)\) y

$$
nW = O(n^{k+1}).
$$

Listar \(n\) objetos ya obliga a \(b = \Omega(n)\), así que \(n^{k+1}\) también es \(O(b^{k+1})\). En esas instancias el costo es polinomial en los bits.

Ocurre cuando la capacidad crece como un polinomio del número de objetos. Con \(n=10\) y \(W=2n=20\), la capacidad ocupa \(b_W = \lfloor \log_2 20 \rfloor + 1 = 5\) bits y la tabla hace del orden de \(nW = 200\) celdas. Si la instancia crece con la misma regla, \(n=20\) y \(W=40\), son \(800\) celdas: el doble de objetos multiplica el trabajo por 4, que es el crecimiento de \(n^2\).

Si la capacidad se dispara con el mismo \(n\), la cuenta cambia. Con \(n=10\) y \(W=10^9\), escribir \(W\) cuesta 30 bits y la tabla tiene del orden de \(10 \times 10^9\) celdas. La lista de diez objetos sigue siendo corta. Ahí \(W\) ya no es polinomial en \(n\), y vuelve el caso de arriba.

**En qué se parece a la primalidad por división.** Probar si \(N\) es primo mirando divisores hasta \(\lfloor \sqrt{N} \rfloor\) es un ciclo de \(\Theta(\sqrt{N})\) vueltas. Si \(N\) tiene \(b\) bits, \(N = \Theta(2^{b})\) y

$$
\sqrt{N} = \Theta(2^{b/2}).
$$

El número de vueltas es el valor de un número de la entrada, igual que \(W\) en la mochila. Con \(N = 2^{40}\) la entrada ocupa 41 bits y el ciclo da \(2^{20} = 1\,048\,576\) vueltas.

Ese parecido no cierra el problema. Para la primalidad, el ciclo hasta \(\sqrt{N}\) tiene esta forma, y en 2002 apareció AKS, que sí es polinomial en los bits de \(N\). Aquí lo demostrado es que **esta** programación dinámica no es polinomial en los bits de la entrada. La cuenta es sobre esta tabla. Queda abierto si el problema tiene otro algoritmo.

**Lo que se mide.** `benchmark.py` deja \(n=40\) fijo y pone \(W = 2^k\) para \(k\) de 4 a 18. La semilla es `random.seed(42)` en cada fila. Los pesos salen uniformes entre 1 y \(W/2\), y los valores entre 1 y 1000. Para cada fila suma los bits de verdad, con `bit_length`, y cronometra la tabla. El script corta cuando una fila pasa de 4 segundos; la última que alcanza a imprimir es \(k=18\), con 5.61 s.

| \(k\) | \(W=2^k\) | bits de \(W\) | bits de la entrada \(b\) | tiempo (s) |
|---|---|---|---|---|
| 4 | 16 | 5 | 467 | 0.000393 |
| 5 | 32 | 6 | 495 | 0.000718 |
| 6 | 64 | 7 | 527 | 0.001291 |
| 7 | 128 | 8 | 566 | 0.002467 |
| 8 | 256 | 9 | 604 | 0.008249 |
| 9 | 512 | 10 | 645 | 0.016141 |
| 10 | 1 024 | 11 | 684 | 0.036805 |
| 11 | 2 048 | 12 | 725 | 0.068323 |
| 12 | 4 096 | 13 | 766 | 0.115172 |
| 13 | 8 192 | 14 | 806 | 0.221518 |
| 14 | 16 384 | 15 | 847 | 0.451542 |
| 15 | 32 768 | 16 | 888 | 0.885742 |
| 16 | 65 536 | 17 | 929 | 1.392581 |
| 17 | 131 072 | 18 | 970 | 2.641650 |
| 18 | 262 144 | 19 | 1 011 | 5.613442 |

El eje horizontal de la gráfica es \(b\), y el vertical es el tiempo. De la primera fila a la última, \(b\) pasa de 467 a 1 011.

![Tiempo al duplicar W, dibujado contra los bits de la entrada](Figure_1.png)

Ese tramo se entiende al separar los bits. En \(k=4\) la capacidad ocupa 5, los 40 pesos ocupan 98 y los 40 valores ocupan 364: \(5+98+364=467\). En \(k=18\) son 19, más 628 de los pesos, más otra vez 364 de los valores: \(19+628+364=1011\). Los valores suman 364 en todas las filas porque el sorteo los deja entre 1 y 1000 y la semilla vuelve a empezar. Lo que crece con \(k\) son los pesos, cerca de un bit por objeto cada vez que \(k\) sube uno.

\(k\) sube de uno en uno. Quien se duplica es \(W=2^k\), y con él el número de celdas \(n(W+1)\). El tiempo va de 0.000393 s a 5.61 s siguiendo esa duplicación. La curva se empina porque el tiempo crece con \(W=2^k\), mientras los bits de la entrada solo pasan de 467 a 1 011, un factor 2.2. El crecimiento es exponencial en los bits de \(W\). El eje de la figura es el tamaño total \(b\), y en ese eje el mismo recorrido es corto.
