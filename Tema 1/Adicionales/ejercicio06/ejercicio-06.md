# Ejercicio 6 — Matriz ordenada por filas y por columnas

★★ · Conferencias 3 y 5.

## Enunciado

Una matriz \(n \times n\) tiene filas y columnas crecientes. Diseña un algoritmo que decida si contiene un valor \(x\) en \(O(n)\) comparaciones, demuestra su correctitud con un invariante, y demuestra con un adversario que no se puede en \(o(n)\).

## Solución

El modelo es el de comparaciones de la sección 3 de la conferencia 5. Una comparación pregunta \(x\) contra una casilla y tiene tres respuestas: menor, igual o mayor. El costo es el número de esas comparaciones. La precondición es que cada fila y cada columna es creciente. La postcondición es si \(x\) está, sin devolver la casilla. Se entra por la esquina superior derecha. Si la casilla es mayor que \(x\), toda la columna hacia abajo también lo es y se tira esa columna. Si es menor, toda la fila hacia la izquierda también lo es y se tira esa fila.

```python
def contiene(A, x):
    n = len(A)
    i, j = 0, n - 1          # esquina superior derecha
    while i < n and j >= 0:
        if A[i][j] == x:
            return True
        if A[i][j] > x:
            j -= 1           # tira la columna
        else:
            i += 1           # tira la fila
    return False
```

El subrectángulo vivo son las filas \([i, n)\) y las columnas \([0, j]\). \(\Phi = (n - i) + (j + 1)\) es la suma de las filas y las columnas que quedan.

### La matriz de cuatro, a mano

\[
\begin{array}{c|cccc}
 & 0 & 1 & 2 & 3 \\ \hline
0 & 0 & 2 & 4 & 6 \\
1 & 2 & 4 & 6 & 10 \\
2 & 4 & 6 & 10 & 12 \\
3 & 6 & 10 & 12 & 14
\end{array}
\]

\(n = 4\) y \(2n - 1 = 7\). Se busca el 7, que no está. Se entra por \((0, 3)\).

| paso | celda | valor | filas | columnas | \(\Phi\) | qué pasa |
|---:|---|---:|---:|---:|---:|---|
| 1 | \((0, 3)\) | 6 | 4 | 4 | 8 | \(6 < 7\), tira la fila 0 |
| 2 | \((1, 3)\) | 10 | 3 | 4 | 7 | \(10 > 7\), tira la columna 3 |
| 3 | \((1, 2)\) | 6 | 3 | 3 | 6 | \(6 < 7\), tira la fila 1 |
| 4 | \((2, 2)\) | 10 | 2 | 3 | 5 | \(10 > 7\), tira la columna 2 |
| 5 | \((2, 1)\) | 6 | 2 | 2 | 4 | \(6 < 7\), tira la fila 2 |
| 6 | \((3, 1)\) | 10 | 1 | 2 | 3 | \(10 > 7\), tira la columna 1 |
| 7 | \((3, 0)\) | 6 | 1 | 1 | 2 | \(6 < 7\), tira la fila 3 |

Cada comparación tira una fila o una columna, y \(\Phi\) baja en 1. Después del paso 7 quedan 0 filas y 1 columna: \(\Phi = 1\) y el subrectángulo está vacío. El 7 no está. Son 7 comparaciones.

El 4 está en \((0, 2)\). La primera comparación ve el 6, que es mayor, y tira la columna 3. \(\Phi\) pasa de 8 a 7. La segunda ve el 4 y devuelve que está. Esa búsqueda cuesta 2. La cota de 7 es el peor caso de una búsqueda, y esta otra búsqueda paga menos.

El caso general es este argumento, ya sin el 7 ni el 4.

### Invariante

Si \(x\) está en la matriz, está en las filas \([i, n)\) y las columnas \([0, j]\).

*Inicialización.* \(i = 0\) y \(j = n - 1\). El subrectángulo es la matriz entera. En el ejemplo, las 4 filas y las 4 columnas.

*Mantenimiento.* El invariante vale al empezar la comparación, con \(i < n\) y \(j \ge 0\).

- Si \(A[i][j] = x\), se devuelve que está. Es la postcondición.
- Si \(A[i][j] > x\), en la columna \(j\) y en toda fila \(r \ge i\) se tiene \(A[r][j] \ge A[i][j] > x\), porque la columna es creciente. Las filas \(r < i\) ya estaban fuera. En el subrectángulo vivo, la columna \(j\) no contiene \(x\). El código deja las columnas \([0, j)\).
- Si \(A[i][j] < x\), en la fila \(i\) y en toda columna \(c \le j\) se tiene \(A[i][c] \le A[i][j] < x\). Las columnas \(c > j\) ya estaban fuera. La fila \(i\) no contiene \(x\). El código deja las filas \([i+1, n)\).

En el 7, el paso 1 tira la fila 0 porque \(6 < 7\), y lo que queda son las filas \([1, 4)\) y las columnas \([0, 3]\). El paso 2 tira la columna 3 porque \(10 > 7\).

*Conclusión.* El ciclo sale cuando \(i = n\) o \(j = -1\). Un lado del subrectángulo mide 0, así que \(x\) no está. Si salió antes, fue porque una casilla valía \(x\).

En el 7 la conclusión es el subrectángulo vacío, con \(\Phi = 1\). En el 4 la conclusión es la comparación igual de \((0, 2)\).

### Potencial

\(\Phi = (n - i) + (j + 1)\). Es un entero \(\ge 0\), las filas vivas más las columnas vivas.

*Inicialización.* \(\Phi = 2n\). En el ejemplo, 8.

*Mantenimiento.* En una comparación que no acierta, uno de los dos sumandos baja en 1 y el otro se queda. \(\Phi\) baja en 1. Mientras el ciclo sigue, los dos sumandos son \(\ge 1\), así que antes de comparar \(\Phi \ge 2\). En el 7 la sucesión es 8, 7, 6, 5, 4, 3, 2. Si la comparación es igual, la búsqueda ya terminó.

*Conclusión.* \(\Phi\) empieza en \(2n\) y cada comparación fallida lo baja en 1. Con \(2n\) ya se habría llegado a 0, y el ciclo se detiene antes: la última comparación fallida parte de \(\Phi \ge 2\) y lo deja en \(\Phi \ge 1\), con un lado en 0. Hay a lo sumo \(2n - 1\) comparaciones, y el ciclo termina. En el 7 se alcanzan las 7, y al salir \(\Phi = 1\).

### Costo

En el peor caso el algoritmo hace \(2n - 1\) comparaciones. Es peor caso de una búsqueda: el 4 paga 2 y el 7 paga 7, y ninguna búsqueda de este algoritmo pasa de ese techo. La memoria extra es un número fijo de índices.

Medido contra \(n\), el lado de la matriz, son \(O(n)\) comparaciones. El algoritmo es polinomial en \(n\).

`matriz.py` no sortea. La matriz de cada \(n\) es la \(D(n)\) de abajo, y el peor caso recorre las claves desde una menos que el mínimo hasta una más que el máximo. Volver a ejecutarlo imprime esta tabla.

| \(n\) | peor caso | \(2n-1\) |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 3 | 3 |
| 3 | 5 | 5 |
| 4 | 7 | 7 |
| 8 | 15 | 15 |
| 16 | 31 | 31 |
| 32 | 63 | 63 |
| 64 | 127 | 127 |

![A la izquierda, Φ al buscar el 7: baja 8, 7, 6, 5, 4, 3, 2. A la derecha, el peor caso medido para n de 1 a 32 cae sobre 2n−1. El punto n = 4 es el caso de arriba, con 7 comparaciones.](comparaciones.png)

### Adversario

La banda son las casillas con \(i + j = n - 1\) o \(i + j = n\). Hay \(n\) de la primera suma y \(n - 1\) de la segunda: \(2n - 1\) casillas. Cada una es un subrectángulo de una entrada.

En el 4 la banda es la de la tabla: \((0,3)\), \((1,2)\), \((2,1)\), \((3,0)\) con suma 3, y \((1,3)\), \((2,2)\), \((3,1)\) con suma 4. Son las 7 casillas que leyó la búsqueda del 7.

La matriz del ejemplo es \(D(4)\), con \(x = 7\). En general,

\[
D(n)_{i,j} =
\begin{cases}
2(i+j) & \text{si } i+j \le n-1, \\
2(i+j)+2 & \text{si } i+j \ge n,
\end{cases}
\]

y la clave del adversario es \(x = 2n - 1\). Un paso a la derecha o hacia abajo sube \(i+j\) en 1. Si no se cruza el corte, el valor sube en 2. Si se pasa de suma \(n-1\) a suma \(n\), se pasa de \(2n-2\) a \(2n+2\): sube en 4. \(D(n)\) tiene filas y columnas crecientes. Todo valor de \(D(n)\) es par, y \(x\) es impar, así que \(x\) no está.

En el 4, quien se detenga antes de leer \((3, 0)\) deja viva esa casilla. Se cambia el 6 por 7:

\[
\begin{array}{c|cccc}
 & 0 & 1 & 2 & 3 \\ \hline
0 & 0 & 2 & 4 & 6 \\
1 & 2 & 4 & 6 & 10 \\
2 & 4 & 6 & 10 & 12 \\
3 & 7 & 10 & 12 & 14
\end{array}
\]

Arriba hay 4 y a la derecha hay 10, y \(4 < 7 < 10\). La matriz sigue creciente, y el 7 está. Las otras quince casillas no cambiaron, así que las seis primeras comparaciones ven los mismos números en las dos matrices. Las dos respuestas, está y no está, siguen abiertas. La séptima comparación es la que cierra ese subrectángulo: en \(D(4)\) ve 6 y descarta la fila, y en la matriz cambiada encuentra el 7.

El caso general es el mismo cambio, ya sin fijar el 4 ni la casilla \((3, 0)\).

Sea \(c = (a, b)\) una casilla de la banda que el algoritmo no leyó, y sea \(D_c\) la matriz \(D(n)\) con esa casilla puesta en \(x = 2n - 1\).

- Si \(a + b = n - 1\), el valor era \(2n - 2\). A la izquierda y arriba, si existen, la suma es \(n - 2\) y el valor es \(2n - 4\). A la derecha y abajo, si existen, la suma es \(n\) y el valor es \(2n + 2\). Queda \(2n - 4 < 2n - 1 < 2n + 2\).
- Si \(a + b = n\), el valor era \(2n + 2\). A la izquierda y arriba la suma es \(n - 1\) y el valor es \(2n - 2\). A la derecha y abajo, si existen, la suma es \(n + 1\) y el valor es \(2n + 4\). Queda \(2n - 2 < 2n - 1 < 2n + 4\).

Esos vecinos existen justo cuando la casilla no está en el borde. El valor nuevo cae entre ellos, y el resto de la matriz no cambia, así que \(D_c\) sigue con filas y columnas crecientes. Como \(x\) es impar, aparece solo en \(c\).

\(D(n)\) y \(D_c\) coinciden en todas las casillas salvo \(c\). Toda comparación hecha contra otra casilla recibe la misma respuesta. Si el algoritmo dice que \(x\) no está, se equivoca en \(D_c\). Si dice que está, se equivoca en \(D(n)\). Las dos matrices piden salidas distintas, y el subrectángulo \(c\) seguía pudiendo contener \(x\).

Un algoritmo correcto tiene que leer las \(2n - 1\) casillas de la banda. En \(D(n)\) eso son al menos \(2n - 1\) comparaciones, que es \(\Omega(n)\). No se puede decidir en \(o(n)\).

El recorrido desde la esquina, sobre esta misma \(D(n)\) y esta misma clave, lee exactamente la banda y ninguna casilla más. `matriz.py` lo comprueba para cada \(n\) de 1 a 64, y también que cada \(D_c\) sigue ordenada y que el algoritmo encuentra ahí el \(x\). El algoritmo hace a lo sumo \(2n - 1\), y el adversario obliga a \(2n - 1\). Las dos cotas son el mismo número, así que en el modelo de comparaciones el algoritmo es óptimo.

### Cota de información

Hay dos salidas: \(x\) está, o no está. La cuenta de la sección 3 de la conferencia 5 da \(\lceil \log_2 2 \rceil = 1\). Una comparación ya separa dos salidas, y la cota no crece con \(n\).

Esa cuenta se queda corta en el sentido de la sección 4 de la conferencia 5. La información cuenta salidas, y el trabajo de justificarlas queda fuera. En el máximo hay \(n\) salidas: la información da \(\lceil \log_2 n \rceil\) y el adversario da \(n - 1\). Aquí hay 2 salidas: la información da 1 y el adversario da \(2n - 1\). El \(\Omega(n)\) sale de las casillas de la banda, no de contar las dos respuestas.

`matriz.html` abre en esta matriz y en el 7. Cada paso es una fila de la tabla: la celda, \(\Phi\) y la fila o la columna que se tira. El 4 y la matriz con \((3, 0) = 7\) usan los mismos enteros.
