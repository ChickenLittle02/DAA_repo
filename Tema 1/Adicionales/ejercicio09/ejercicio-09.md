# Ejercicio 9 — Una mezcla que ahorra una comparación

★★ · Conferencia 5.

## Enunciado

Una mezcla de dos listas ordenadas de largo \(n\) deja de comparar cuando a la primera lista le queda un solo elemento, y lo pone al final. Cuenta cuántas comparaciones hace en el peor caso. Sin probarla, usa la sección 6 de la conferencia 5 para decidir si es correcta, y construye con el adversario la entrada en la que falla.

## Solución

El modelo es el de comparaciones de la sección 3 de la conferencia 5. Una comparación pregunta un elemento de \(A\) contra uno de \(B\) y tiene dos respuestas: \(\le\) o \(>\). El costo es el número de esas comparaciones. La precondición es que las dos listas están ordenadas de forma no decreciente y las dos miden \(n \ge 1\). La postcondición es la unión en orden no decreciente.

La mezcla de la sección 6 saca un elemento en cada comparación y deja salir al último sin comparar. Esta versión se detiene antes. El ciclo sigue mientras a \(A\) le quede más de un elemento y a \(B\) le quede alguno. Si \(B\) se acaba, vuelca el resto de \(A\). Si a \(A\) le queda un elemento, vuelca el resto de \(B\) y después ese elemento, que es ponerlo al final.

```python
def mezcla(A, B):
    R, i, j = [], 0, 0
    n = len(A)
    while i < n - 1 and j < n:
        if A[i] <= B[j]:
            R.append(A[i])
            i += 1
        else:
            R.append(B[j])
            j += 1
    if j == n:
        R.extend(A[i:])
    else:
        R.extend(B[j:])
        R.append(A[i])
    return R
```

\(\Phi = (n - 1 - i) + (n - j)\). Es lo que todavía se podría comparar de \(A\), sin el último, más lo que queda de \(B\).

### El caso de cuatro, a mano

\[
A = [1,\ 3,\ 6,\ 7], \qquad B = [2,\ 4,\ 5,\ 8].
\]

\(n = 4\), \(2n - 2 = 6\) y \(2n - 1 = 7\). La unión ordenada es \([1, 2, 3, 4, 5, 6, 7, 8]\).

| paso | \(i\) | \(j\) | \(\Phi\) | compara | sale |
|---:|---:|---:|---:|---|---:|
| 1 | 0 | 0 | 7 | \(1 \le 2\) | 1 |
| 2 | 1 | 0 | 6 | \(3 > 2\) | 2 |
| 3 | 1 | 1 | 5 | \(3 \le 4\) | 3 |
| 4 | 2 | 1 | 4 | \(6 > 4\) | 4 |
| 5 | 2 | 2 | 3 | \(6 > 5\) | 5 |
| 6 | 2 | 3 | 2 | \(6 \le 8\) | 6 |

Al salir, \(i = 3\), \(j = 3\) y \(\Phi = 1\). El ciclo vuelca el 8 y después el 7. La salida es \([1, 2, 3, 4, 5, 6, 8, 7]\). El 7 tenía que salir antes que el 8, y ese par no se comparó. Son 6 comparaciones.

La misma cuenta, con otra pareja, deja la salida bien. \(A = [1, 2, 8, 9]\) y \(B = [3, 4, 5, 6]\). Las seis comparaciones sacan 1, 2, 3, 4, 5 y 6. \(B\) se acaba, \(\Phi\) queda en 1, y se vuelca \([8, 9]\). La salida es \([1, 2, 3, 4, 5, 6, 8, 9]\), que es la unión. El techo de \(2n - 2\) también se alcanza en una entrada cuya salida es la mezcla.

La intercalada de la sección 6, con este mismo \(n\), es \(A = [0, 2, 4, 6]\) y \(B = [1, 3, 5, 7]\). Salen 0, 1, 2, 3 y 4 en cinco comparaciones, \(\Phi\) queda en 2, y el cierre pone 5, 7 y después 6. La salida es \([0, 1, 2, 3, 4, 5, 7, 6]\). El 6 tenía que salir antes que el 7.

El caso general es este argumento, ya sin el 7 ni el 4.

### Potencial

\(\Phi = (n - 1 - i) + (n - j)\). Es un entero \(\ge 0\).

*Inicialización.* \(i = j = 0\). \(\Phi = 2n - 1\). En el ejemplo, 7.

*Mantenimiento.* Al entrar a una vuelta, \(i \le n - 2\) y \(j \le n - 1\), así que los dos sumandos son \(\ge 1\) y \(\Phi \ge 2\). Se emite un elemento. Si sale \(A[i]\), \(i\) sube en 1 y el primer sumando baja en 1. Si sale \(B[j]\), \(j\) sube en 1 y el segundo baja en 1. \(\Phi\) baja en 1, y los dos sumandos siguen \(\ge 0\): \(i\) no pasa de \(n - 1\) y \(j\) no pasa de \(n\). En el ejemplo, \(\Phi\) hace 7, 6, 5, 4, 3, 2, y al salir queda en 1.

*Conclusión.* \(\Phi\) empieza en \(2n - 1\) y cada comparación lo baja en 1, así que el ciclo termina. Sale cuando \(i = n - 1\) o cuando \(j = n\). Si sale por \(i\), \(j\) sigue siendo \(< n\) y el segundo sumando es \(\ge 1\). Si sale por \(j\), \(i\) sigue siendo \(\le n - 2\) y el primero es \(\ge 1\). Al salir, \(\Phi \ge 1\). El número de comparaciones es \((2n - 1) - \Phi\), con el \(\Phi\) del cierre, y eso es \(\le 2n - 2\). Se alcanza el \(2n - 2\) cuando ese \(\Phi\) es 1. En el ejemplo son 6, que es \(2 \cdot 4 - 2\).

Con \(n = 1\) el ciclo no entra. \(\Phi\) empieza en 1 y se queda en 1, y hay 0 comparaciones. También es \(2 \cdot 1 - 2\).

### Costo

En el peor caso esta mezcla hace \(2n - 2\) comparaciones. Es peor caso de una entrada: la intercalada de arriba paga 5, las dos de \(\Phi = 1\) pagan 6, y ninguna entrada pasa de \(2n - 2\). La memoria extra es la salida, de largo \(2n\).

Medido contra \(n\), el largo de cada lista, son \(O(n)\) comparaciones. El algoritmo es polinomial en \(n\).

La mezcla de la sección 6 hace a lo sumo \(2n - 1\): cada comparación saca un elemento y el último sale sin comparar. El teorema de esa sección dice que \(2n - 1\) comparaciones son también el mínimo de cualquier mezcla correcta, en el peor caso. Esta versión hace a lo sumo \(2n - 2\) en toda entrada. El techo queda una comparación por debajo de ese mínimo, así que hay entradas cuya salida no es la mezcla. La cota \(2n - 2\) es un techo de lo que hace esta versión. La mínima de una mezcla correcta es \(2n - 1\). Difieren en 1.

`mezcla.py` no sortea en esta tabla. Para cada \(n\) de 1 a 8 recorre las \(\binom{2n}{n}\) formas de repartir \(0, 1, \ldots, 2n - 1\) en dos listas ordenadas de largo \(n\), y se queda con el máximo de comparaciones. Volver a ejecutarlo imprime esta tabla.

| \(n\) | peor caso | \(2n-2\) | \(2n-1\) | fallos | \(\binom{2n}{n}\) |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 1 | 1 | 2 |
| 2 | 2 | 2 | 3 | 3 | 6 |
| 3 | 4 | 4 | 5 | 10 | 20 |
| 4 | 6 | 6 | 7 | 35 | 70 |
| 5 | 8 | 8 | 9 | 126 | 252 |
| 6 | 10 | 10 | 11 | 462 | 924 |
| 7 | 12 | 12 | 13 | 1716 | 3432 |
| 8 | 14 | 14 | 15 | 6435 | 12870 |

En las ocho filas el peor caso es \(2n - 2\), una menos que la cota de la sección 6. Los fallos son la mitad de las entradas. El caso \(n = 4\) es el de arriba: 6 contra 7, y 35 fallos de 70. En la gráfica, de 1 a 8 el punto es ese máximo, sobre todas las entradas. De 9 a 32 es el costo de la familia del caso del 7, que también hace \(2n - 2\).

![A la izquierda, Φ en el caso del 7: baja 7, 6, 5, 4, 3, 2 y al salir queda en 1. A la derecha, el peor caso medido para n de 1 a 32 cae sobre 2n−2, una comparación por debajo de 2n−1. El punto n = 4 es el caso de arriba, con 6 comparaciones.](comparaciones.png)

### Adversario

La sección 6 arma el adversario sobre la intercalada \(a_1 < b_1 < \cdots < a_n < b_n\). Esa cadena tiene \(2n - 1\) pares de vecinos, y cada par junta un elemento de cada lista. Si un algoritmo termina sin haber comparado uno de esos pares, se intercambian los dos valores. Las listas siguen ordenadas, porque entre esos dos no hay nadie. Las comparaciones ya hechas dan la misma respuesta, porque ninguna juntaba a los dos y el orden de cada uno con el resto no cambia. La salida correcta sí cambia. El algoritmo, que vio las mismas respuestas, se equivoca en una de las dos entradas.

En el caso del 7 la unión ordenada es \(1 < 2 < 3 < 4 < 5 < 6 < 7 < 8\). Los vecinos que vienen de listas distintas son \((1, 2)\), \((2, 3)\), \((3, 4)\), \((5, 6)\) y \((7, 8)\). El 4 y el 5 son los dos de \(B\), y el 6 y el 7 son los dos de \(A\). Las seis comparaciones fueron \(1 \le 2\), \(3 > 2\), \(3 \le 4\), \(6 > 4\), \(6 > 5\) y \(6 \le 8\). El 7 no entró en ninguna. El par \((7, 8)\) quedó sin comparar.

Se intercambian el 7 y el 8:

\[
A' = [1,\ 3,\ 6,\ 8], \qquad B' = [2,\ 4,\ 5,\ 7].
\]

Las dos siguen ordenadas: el 6 era menor que el 7, así que es menor que el 8, y el 5 era menor que el 7. Sobre \(A'\) y \(B'\) las mismas posiciones contestan \(1 \le 2\), \(3 > 2\), \(3 \le 4\), \(6 > 4\), \(6 > 5\) y \(6 \le 7\). La sexta respuesta sigue siendo \(\le\). El algoritmo toma las mismas ramas y emite las mismas posiciones: el prefijo \(1, 2, 3, 4, 5, 6\), después el último de \(B\) y después el último de \(A\). En \(A'\) y \(B'\) esos dos son 7 y 8, y la salida \([1, 2, 3, 4, 5, 6, 7, 8]\) es la unión. En la entrada original esos dos son 8 y 7, y la salida deja el 7 detrás del 8. Las respuestas no distinguieron las dos entradas, y las uniones pedían salidas distintas. La original es la entrada en la que falla.

La intercalada del apartado anterior es la cadena de la sección 6, ya con \(n = 4\). El algoritmo compara cinco pares y se detiene con el 6 y el 7 sin comparar. El cierre los pone al revés: 7 y después 6.

### Qué entradas fallan

Durante el ciclo, \(R\) es la unión ordenada de \(A[0..i)\) y \(B[0..j)\), y todo lo que queda en \(A[i..]\) o en \(B[j..]\) es \(\ge\) que todo elemento de \(R\).

*Inicialización.* \(R\) está vacío e \(i = j = 0\). Los dos prefijos están vacíos.

*Mantenimiento.* El invariante vale al comparar, con \(i \le n - 2\) y \(j \le n - 1\). Las dos cabezas son \(\ge\) que todo lo ya escrito, si \(R\) tiene algo. La que se emite es \(\le\) que la otra. El resto de su lista es \(\ge\) que ella, porque la lista está ordenada, y el resto de la otra lista es \(\ge\) que la otra cabeza, luego \(\ge\) que la emitida. Al agregarla, \(R\) sigue ordenado y lo que queda sigue estando por encima.

*Conclusión.* El ciclo sale por uno de los dos lados.

- Si \(j = n\), \(R\) es la unión ordenada de \(A[0..i)\) y de todo \(B\), con \(i \le n - 1\). Lo que queda de \(A\) está por encima de \(R\), así que está por encima de todo \(B\), y sigue ordenado. Volcarlo deja la unión ordenada.
- Si \(i = n - 1\), entonces \(j < n\). \(R\) es la unión ordenada de \(A[0..n-1)\) y de \(B[0..j)\). El resto \(B[j..]\) está por encima de \(R\) y está ordenado, así que volcarlo deja una lista ordenada. Detrás va \(A[n - 1]\). Ese resto incluye a \(B[n - 1]\), que es su máximo. La lista sigue ordenada si y solo si \(A[n - 1] \ge B[n - 1]\).

Si \(A[n - 1] < B[n - 1]\), el ciclo no puede haber salido por \(j = n\). Cada elemento de \(B\), y en particular \(B[n - 1]\), habría salido contra una cabeza \(A[i]\) con \(i \le n - 2\), y esa cabeza era \(> B[n - 1]\). Como \(A\) está ordenado, \(A[n - 1] \ge A[i] > B[n - 1]\). La salida por \(j = n\) obliga \(A[n - 1] > B[n - 1]\). Entonces \(A[n - 1] < B[n - 1]\) cae en el otro cierre: se vuelca un resto de \(B\) que termina en \(B[n - 1]\), y detrás queda \(A[n - 1]\), que es menor. La salida no está ordenada.

Si \(A[n - 1] > B[n - 1]\), o son iguales, el cierre que toque deja la unión ordenada. En el ejemplo, \(7 < 8\) y la salida termina en 8, 7. En la pareja que acierta, \(9 > 6\) y \(B\) se acaba. Con iguales, \(A = [1, 2]\) y \(B = [1, 2]\): sale el 1 de \(A\), y el cierre pone 1, 2 y después el 2. La salida \([1, 1, 2, 2]\) es la unión.

La mezcla falla exactamente en las entradas con \(A[n - 1] < B[n - 1]\). En el caso del 7 esa desigualdad es \(7 < 8\). En la intercalada es \(6 < 7\).

### Qué fracción son

El espacio es el de la sección 6: \(2n\) valores distintos, ya ordenados, y cada entrada elige cuáles \(n\) van a \(A\). Hay \(\binom{2n}{n}\) entradas. El máximo de los \(2n\) cae en \(B\) si y solo si \(A[n - 1] < B[n - 1]\), que es justo cuando la mezcla falla.

Esas entradas eligen los \(n\) elementos de \(A\) entre los otros \(2n - 1\) valores. Son \(\binom{2n - 1}{n}\). Y

\[
\binom{2n}{n} = \frac{2n}{n} \binom{2n - 1}{n - 1} = 2 \binom{2n - 1}{n - 1},
\]

con \(\binom{2n - 1}{n} = \binom{2n - 1}{n - 1}\). La mitad de las entradas dejan el máximo en \(B\). La fracción es \(\dfrac{1}{2}\), para todo \(n \ge 1\).

En el 4 son 35 de 70. La tabla de arriba, fila por fila, es esa mitad: 1 de 2, 3 de 6, 10 de 20, y así hasta 6435 de 12870. `mezcla.py` comprueba además, en cada una de esas entradas, que la salida difiere de la unión si y solo si el último de \(A\) es menor que el último de \(B\).

### El torneo de la sección 8

El atajo del torneo se salta al rival de la primera ronda del máximo y busca al segundo mayor entre los rivales que quedan. Gasta \(n + \lceil \log_2 n \rceil - 3\) comparaciones, una menos que el mínimo de la sección 7. Por la misma razón que esta mezcla, hay entradas en las que se equivoca: falla exactamente cuando ese rival de la primera ronda es el segundo mayor. En una permutación al azar, el compañero de pareja del máximo es cualquiera de los otros \(n - 1\) elementos, todos con la misma probabilidad. La fracción es \(\dfrac{1}{n - 1}\).

Las dos fracciones no se parecen. La de la mezcla es \(\dfrac{1}{2}\) para todo \(n\). La del torneo baja cuando \(n\) crece. Una prueba que sortea una intercalación de dos listas ve el fallo de la mezcla cerca de la mitad de las veces, y esa proporción se mantiene en las listas largas. La misma cantidad de permutaciones ve el fallo del torneo cada vez menos.

`mezcla.py` sortea las dos con la semilla fija. La mezcla usa `random.Random(20261109)`: cada prueba elige \(n\) valores de \(0, \ldots, 2n - 1\) para \(A\) y deja el resto en \(B\). El torneo usa `random.Random(11)`, la semilla de la sección 8: cada prueba es una permutación de \(n\) valores distintos. Volver a ejecutarlo imprime esta tabla.

| \(n\) | pruebas | mezcla | torneo | \(1/(n-1)\) |
|---:|---:|---:|---:|---:|
| 8 | 20000 | 50.38 % | 14.31 % | 14.29 % |
| 16 | 20000 | 50.52 % | 6.82 % | 6.67 % |
| 64 | 20000 | 50.45 % | 1.67 % | 1.59 % |
| 256 | 20000 | 50.13 % | 0.37 % | 0.39 % |
| 1024 | 20000 | 49.18 % | 0.09 % | 0.10 % |

Las pruebas al azar atrapan el error de la mezcla: en todas las filas el porcentaje se queda junto al 50 %. El del torneo cae con \(1/(n - 1)\). Con \(n = 1024\), la misma batería de 20000 pruebas que ve unas diez mil mezclas mal ve el atajo del torneo en el orden del uno por mil. La cota de la sección 6 ve el error de la mezcla sin sortear, porque \(2n - 2\) ya está por debajo de \(2n - 1\). La cota de la sección 7 ve el del torneo del mismo modo.

![La mezcla se queda junto al 50 % desde n = 8 hasta n = 1024. El torneo con el atajo cae sobre 1/(n−1): en n = 8 está cerca del 14 %, y en n = 1024 ya está en el orden del uno por mil.](fallos.png)

`mezcla.html` abre en \(A = [1, 3, 6, 7]\) y \(B = [2, 4, 5, 8]\). Cada comparación es una fila de la tabla, con el mismo \(\Phi\). El cierre vuelca el 8 y después el 7. La pareja que acierta y la intercalada usan los mismos enteros.
