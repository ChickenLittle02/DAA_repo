# Ejercicio 7 — Mediana de dos arreglos ordenados

★★★ · Conferencias 2, 3 y 5.

## Enunciado

Dados dos arreglos ordenados de largo \(n\), el \(n\)-ésimo menor de los \(2n\) elementos. Diseña un algoritmo \(O(\log n)\), demuestra su correctitud y da la cota de información. Di si el algoritmo y la cota coinciden, salvo constantes.

## Solución

El modelo es el de comparaciones de la sección 3 de la conferencia 5. Una comparación pregunta un elemento de \(A\) contra uno de \(B\) y tiene dos respuestas: \(\le\) o \(>\). El costo es el número de esas comparaciones. La precondición es que los dos arreglos están ordenados de forma no decreciente y los dos miden \(n \ge 1\). La postcondición es el \(n\)-ésimo menor de los \(2n\) elementos: en la unión ordenada, el que ocupa el lugar \(n\), contando desde 1. Si hay repetidos, cada copia ocupa un lugar.

El rango que se busca es \(k\), también desde 1. Al empezar, \(k = n\). Los tramos vivos son \(A[ia, ia+na)\) y \(B[ib, ib+nb)\). Mientras \(k > 1\) se comparan los elementos que están \(\lfloor k/2 \rfloor\) lugares adentro de cada tramo. El de la rama que pierde deja ese prefijo afuera, y \(k\) baja en lo mismo. Al llegar a \(k = 1\), el mínimo de las dos cabezas es la respuesta. \(\Phi = na + nb\) es el tamaño de lo que queda.

```python
def n_esimo(A, B):
    ia = ib = 0
    na = nb = k = len(A)          # rango k dentro de lo que queda
    while k > 1:
        mitad = k // 2
        if A[ia + mitad - 1] <= B[ib + mitad - 1]:
            ia += mitad           # tira floor(k/2) elementos de A
            na -= mitad
        else:
            ib += mitad           # tira floor(k/2) elementos de B
            nb -= mitad
        k -= mitad
    if A[ia] <= B[ib]:
        return A[ia]
    return B[ib]
```

### Los dos arreglos de cuatro, a mano

\[
A = [1,\ 4,\ 7,\ 10], \qquad B = [2,\ 5,\ 8,\ 11].
\]

La unión ordenada es \([1, 2, 4, 5, 7, 8, 10, 11]\). El cuarto es 5. \(n = 4\), \(\lceil \log_2 4 \rceil + 1 = 3\) y \(\lceil \log_2(4+1) \rceil = 3\).

| paso | \(A\) vivo | \(B\) vivo | \(k\) | \(\Phi\) | compara | qué pasa |
|---:|---|---|---:|---:|---|---|
| 1 | [1, 4, 7, 10] | [2, 5, 8, 11] | 4 | 8 | \(4 \le 5\) | tira [1, 4], la mitad de \(A\). Queda \(k = 2\) |
| 2 | [7, 10] | [2, 5, 8, 11] | 2 | 6 | \(7 > 2\) | tira [2] de \(B\). Queda \(k = 1\) |
| 3 | [7, 10] | [5, 8, 11] | 1 | 5 | \(7 > 5\) | devuelve 5 |

La primera comparación tira 2 elementos, la mitad de \(A\). La segunda tira \(\lfloor 2/2 \rfloor = 1\) elemento de \(B\). En las dos se descarta de uno solo de los arreglos. \(\Phi\) baja de 8 a 6 y de 6 a 5. El rango pasa de 4 a 2 y de 2 a 1. Son 3 comparaciones, y el 5 es el mínimo de 7 y 5.

Al revés, \(A = [2, 5, 8, 11]\) y \(B = [1, 4, 7, 10]\). La primera comparación ve \(5 > 4\) y tira la mitad de \(B\), el tramo [1, 4]. Después ve \(2 \le 7\) y tira el 2. \(\Phi\) hace otra vez 8, 6, 5, y el mínimo de 5 y 7 devuelve 5. También son 3 comparaciones. La comparación elige de qué arreglo se tiran los \(\lfloor k/2 \rfloor\) elementos. La cantidad es la misma en las dos ramas.

Con repetidos, \([1, 5, 5, 8]\) y \([5, 5, 6, 9]\). La unión es \([1, 5, 5, 5, 5, 6, 8, 9]\) y el cuarto es 5. La primera comparación ve \(5 \le 5\) y tira el prefijo de \(A\). También devuelve 5 en 3 comparaciones.

El caso general es este argumento, ya sin el 5 ni el 4.

### Invariante

El \(k\)-ésimo menor de los dos tramos vivos es el \(n\)-ésimo menor de los arreglos originales. Además los dos tramos miden al menos \(k\).

*Inicialización.* \(ia = ib = 0\) y \(na = nb = k = n\). Los tramos son los arreglos enteros, y el rango que se busca es \(n\). Los dos miden \(k\). En el ejemplo, \(k = 4\) y \(\Phi = 8\).

*Mantenimiento.* El invariante vale al empezar la vuelta, con \(k \ge 2\). Sea \(p = \lfloor k/2 \rfloor\). Los dos tramos miden al menos \(k\), así que \(p\) cabe en los dos. Sean \(x = A[ia+p-1]\) e \(y = B[ib+p-1]\). Si \(y < x\), el argumento es el mismo con los arreglos cambiados. En el caso \(x \le y\) se descartan los \(p\) primeros del tramo de \(A\), y el rango pasa a \(k - p\).

Esos \(p\) elementos forman el multiconjunto \(D\). El último vale \(x\) y los anteriores son \(\le x\). Sea \(U\) la unión de los dos tramos y \(N = |U|\). El sufijo de \(A\) que empieza en \(x\) y el sufijo de \(B\) que empieza en \(y\) son disjuntos, y todos sus elementos son \(\ge x\). Entre los dos tienen \(N - 2p + 2\) elementos. Como \(2p \le k\), son al menos \(N - k + 2\). Hay entonces a lo sumo \(k - 2\) elementos estrictamente menores que \(x\). El \(k\)-ésimo de \(U\), llamado \(z\), cumple \(z \ge x\). En el 5, \(x = 4\), hay dos menores que 4, y \(z = 5\).

Se aparta de ese sufijo el propio elemento \(x\) de \(A\), que está en \(D\). El resto del sufijo queda fuera de \(D\), mide al menos \(N - k + 1\) y sigue siendo \(\ge x\). Los elementos menores que \(x\), más las copias de \(x\) que están en \(D\), viven fuera de ese resto, así que suman a lo sumo \(k - 1\).

\(D\) tiene \(p\) elementos y todos son \(\le x\): \(d\) iguales a \(x\) y \(p - d\) menores. Al sacarlos, el \(k\)-ésimo de lo que queda vuelve a ser \(z\).

- Si \(z > x\), los \(p\) elementos de \(D\) son menores que \(z\). Había a lo sumo \(k - 1\) elementos menores que \(z\). Se van estos \(p\), y en lo que queda hay a lo sumo \(k - p - 1\) elementos menores que \(z\). Los elementos \(\le z\) eran al menos \(k\), y \(D\) está entre ellos, así que quedan al menos \(k - p\). \(z\) sigue en la unión. Es el \((k-p)\)-ésimo de lo que queda. En el 5 se tiran [1, 4], los dos menores que 5, y el rango pasa de 4 a 2.
- Si \(z = x\), queda al menos una copia de \(x\) fuera de \(D\). Las copias de \(x\) dentro de \(D\), más los elementos menores que \(x\), suman a lo sumo \(k - 1\), y hay al menos \(k\) elementos \(\le x\). Los menores que \(x\) que sobreviven son a lo sumo \(k - p - 1\): esos menores más las \(d\) copias sumaban a lo sumo \(k - 1\), y se fueron los \(p - d\) menores que estaban en \(D\). Los elementos \(\le x\) que sobreviven son al menos \(k - p\). \(z\) es el \((k-p)\)-ésimo de lo que queda. Es el empate \(5 \le 5\): se tira un 5 del primer arreglo y el cuarto sigue siendo 5.

El tramo que no se toca medía al menos \(k\), así que mide al menos \(k - p\). El que se toca medía al menos \(k\) y pierde \(p\), así que también mide al menos \(k - p\). Las dos partes del invariante pasan al rango nuevo, que es \(\lceil k/2 \rceil\).

*Conclusión.* El ciclo sale cuando \(k = 1\). Los dos tramos siguen midiendo al menos 1. El primer menor de la unión es el menor de las dos cabezas, porque cada tramo está ordenado y el resto es \(\ge\) su cabeza. Por el invariante, ese mínimo es el \(n\)-ésimo de los arreglos originales. En el 5 las cabezas son 7 y 5, y se devuelve 5.

### Potencial

\(\Phi = na + nb\). Es un entero, el tamaño de lo que queda. Mientras \(k \ge 1\), el invariante da \(\Phi \ge 2k \ge 2\).

*Inicialización.* \(\Phi = 2n\). En el ejemplo, 8.

*Mantenimiento.* En una vuelta con \(k \ge 2\) se tiran \(p = \lfloor k/2 \rfloor \ge 1\) elementos de uno de los dos. \(\Phi\) baja en \(p\). El rango pasa de \(k\) a \(k - p = \lceil k/2 \rceil\), que es menor que \(k\). En el 5, \(\Phi\) hace 8, 6, 5 y \(k\) hace 4, 2, 1.

*Conclusión.* \(\Phi\) baja en cada vuelta del ciclo, así que el ciclo termina. El rango, además, se reemplaza por su techo partido a la mitad. Sea \(t = \lceil \log_2 n \rceil\). Para \(n = 1\), \(t = 0\) y el ciclo no entra: queda la comparación de las dos cabezas. Para \(n \ge 2\) se tiene \(2^{t-1} < n \le 2^t\). Después de \(s\) vueltas el rango es \(\lceil n / 2^s \rceil\). Con \(s = t - 1\) ese valor es al menos 2, y con \(s = t\) es 1. El ciclo da exactamente \(t\) vueltas y sale con \(k = 1\). En el 4, \(t = 2\): son las dos primeras filas, y la tercera es el mínimo.

### Costo

Toda entrada hace \(\lceil \log_2 n \rceil + 1\) comparaciones: las \(t\) vueltas y el mínimo de las cabezas. Todas pagan lo mismo, porque la rama elige el arreglo y la cantidad tirada es \(\lfloor k/2 \rfloor\) en las dos. En el 4 son 3, al derecho y al revés. La memoria extra es un número fijo de índices.

Medido contra \(n\), el largo de cada arreglo, son \(O(\log n)\) comparaciones. El algoritmo es polinomial en \(n\).

`mediana.py` no sortea. Para cada \(n\) de 1 a 64 mide la familia de los \(n+1\) cortes, los dos arreglos separados, el interlazado de pares e impares y el arreglo constante. Volver a ejecutarlo imprime esta tabla. Lo medido es lo que el algoritmo hace en todas esas entradas.

| \(n\) | medido | \(\lceil \log_2 n \rceil + 1\) | \(\lceil \log_2(n+1) \rceil\) |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 |
| 3 | 3 | 3 | 2 |
| 4 | 3 | 3 | 3 |
| 7 | 4 | 4 | 3 |
| 8 | 4 | 4 | 4 |
| 15 | 5 | 5 | 4 |
| 16 | 5 | 5 | 5 |
| 31 | 6 | 6 | 5 |
| 32 | 6 | 6 | 6 |
| 64 | 7 | 7 | 7 |

Con \(n = 3\), \(A = [1, 3, 8]\) y \(B = [2, 5, 9]\). La unión es \([1, 2, 3, 5, 8, 9]\) y el tercero es 3. Ve \(1 \le 2\) y tira el 1; ve \(3 > 2\) y tira el 2; el mínimo de 3 y 5 devuelve 3. \(\Phi\) hace 6, 5, 4. Son 3 comparaciones, y la información de abajo pide 2. Es el primer \(n\) en que las dos columnas se separan por uno.

![A la izquierda, Φ al buscar el 5: baja 8, 6, 5. A la derecha, lo medido para n de 1 a 32 cae sobre ⌈log₂ n⌉+1, y la información es ⌈log₂(n+1)⌉. El punto n = 4 es el caso de arriba: las dos valen 3.](comparaciones.png)

### Cota de información

El orden de cada arreglo ya está dado. La comparación dice cómo se intercala un elemento de \(A\) con uno de \(B\). El \(n\)-ésimo queda decidido por cuántos de los \(n\) menores salen de \(A\). Ese número \(i\) va de 0 a \(n\). Son \(n+1\) candidatos, y \(n+1\) es \(\Theta(n)\).

Para cada \(i\) hay un par de arreglos ordenados cuyo \(n\)-ésimo es el valor \(V = n + i\). Hay \(n - 1\) enteros menores que \(V\) y \(n\) mayores. Si \(i = 0\), \(A\) se queda con los \(n\) mayores y \(B\) con los \(n - 1\) menores seguidos de \(V\). El \(n\)-ésimo es \(V\), y los \(n\) menores salen todos de \(B\). Si \(i \ge 1\), \(A\) recibe \(i - 1\) menores, después \(V\), y \(n - i\) mayores; \(B\) recibe los \(n - i\) menores que sobran y los \(i\) mayores que sobran. Hay exactamente \(n - 1\) elementos menores que \(V\), así que \(V\) es el \(n\)-ésimo. Los \(n+1\) valores son \(n, n+1, \ldots, 2n\), todos distintos.

En el 4 esos valores son 4, 5, 6, 7 y 8. El corte \(i = 0\) es \(A = [5, 6, 7, 8]\) y \(B = [1, 2, 3, 4]\): el cuarto es 4. El corte \(i = 2\) es \(A = [3, 6, 7, 8]\) y \(B = [4, 5, 9, 10]\): la unión es \([3, 4, 5, 6, 7, 8, 9, 10]\) y el cuarto es 6. `mediana.py` arma los \(n+1\) cortes para cada \(n\) de 1 a 64 y comprueba que las respuestas son esos valores.

Una comparación tiene dos respuestas. Si cada una de las \(n+1\) entradas se resolviera en menos de \(\lceil \log_2(n+1) \rceil\) comparaciones, dos entradas con \(n\)-ésimos distintos seguirían el mismo camino y devolverían el mismo valor. Hacen falta \(\lceil \log_2(n+1) \rceil\) comparaciones en el peor caso. Eso es \(\Omega(\log n)\).

El algoritmo hace \(\lceil \log_2 n \rceil + 1\). La diferencia con \(\lceil \log_2(n+1) \rceil\) es 0 o 1. Son iguales cuando \(n\) es potencia de 2. Si no lo es, el algoritmo hace una comparación más. En el 4 las dos valen 3, y el algoritmo alcanza la cota. En el 3 hace 3, y la información pide 2. Las dos cotas coinciden salvo esa constante aditiva. En el orden, las dos son \(\Theta(\log n)\).

`mediana.html` abre en estos dos arreglos y en el 5. Cada paso es una fila de la tabla: los tramos vivos, \(k\), \(\Phi\) y lo que se tira. El par al revés y el de \(n = 3\) usan los mismos enteros.
