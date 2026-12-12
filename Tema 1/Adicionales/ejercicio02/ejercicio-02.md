# Ejercicio 2 — Búsqueda binaria

★ · Conferencias 3 y 5.

## Enunciado

Da el invariante y el potencial de la búsqueda binaria, y la cota de información que la hace óptima.

## Solución

El modelo es el de comparaciones de la sección 3 de la conferencia 5. Una comparación pregunta la clave contra una casilla y tiene tres respuestas: menor, igual o mayor. El costo es el número de esas comparaciones. La precondición es que el arreglo está ordenado de forma no decreciente. La postcondición es un índice donde está la clave, o \(-1\) si no está. Es la búsqueda binaria de Estructuras de Datos, con el intervalo semiabierto \([lo, hi)\) de la sección 1 de la conferencia 3: el potencial de esa sección es \(hi - lo\), que aquí es el largo del intervalo.

```python
def buscar(A, x):
    lo, hi = 0, len(A)          # [lo, hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if A[mid] == x:
            return mid
        if A[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return -1
```

### El arreglo de siete, a mano

\[
A = [2,\ 5,\ 8,\ 11,\ 14,\ 17,\ 20].
\]

\(n = 7\) y \(\lceil \log_2 (7+1) \rceil = 3\). Se busca el 14. El largo es \(\Phi = hi - lo\). Las respuestas abiertas son los índices del intervalo, más «no está»: son \(\Phi + 1\).

| vuelta | intervalo | \(\Phi\) | respuestas | mid | \(A[\mathrm{mid}]\) | qué pasa |
|---|---|---:|---:|---:|---:|---|
| 1 | \([0, 7)\) | 7 | 8 | 3 | 11 | \(11 < 14\), queda \([4, 7)\) |
| 2 | \([4, 7)\) | 3 | 4 | 5 | 17 | \(17 > 14\), queda \([4, 5)\) |
| 3 | \([4, 5)\) | 1 | 2 | 4 | 14 | \(14 = 14\), devuelve 4 |

Son 3 comparaciones. El largo pasa de 7 a 3 y de 3 a 1: cada vez es \(\lfloor \Phi/2 \rfloor\). Las respuestas pasan de 8 a 4 y de 4 a 2.

El 12 comparte las dos primeras vueltas. En la tercera, \(14 > 12\), el intervalo queda \([4, 4)\) y \(\Phi = 0\). Solo sigue abierta la respuesta «no está», y el algoritmo devuelve \(-1\). También son 3 comparaciones.

El 11 está en la casilla 3. La primera comparación ya es igual y devuelve 3. Esa búsqueda cuesta 1. La cota de 3 es el peor caso de una búsqueda, y esta otra búsqueda paga menos.

El caso general es este mismo argumento, ya sin el 14 ni el 7.

### Invariante

Si \(x\) está en \(A\), su índice está en \([lo, hi)\).

*Inicialización.* \(lo = 0\) y \(hi = n\). El intervalo es el arreglo entero.

*Mantenimiento.* El invariante vale al empezar la vuelta, y \(lo \le \mathrm{mid} < hi\).

- Si \(A[\mathrm{mid}] = x\), se devuelve \(\mathrm{mid}\). Es la postcondición.
- Si \(A[\mathrm{mid}] < x\), toda casilla de índice \(\le \mathrm{mid}\) es \(\le A[\mathrm{mid}] < x\), porque el arreglo está ordenado. Ahí no está \(x\). El índice, si existe, está en \([\mathrm{mid}+1,\ hi)\), y el código escribe exactamente ese intervalo.
- Si \(A[\mathrm{mid}] > x\), toda casilla de índice \(\ge \mathrm{mid}\) es \(\ge A[\mathrm{mid}] > x\). El índice, si existe, está en \([lo,\ \mathrm{mid})\).

*Conclusión.* El ciclo sale cuando \(lo = hi\). El intervalo está vacío, así que \(x\) no está en \(A\) y se devuelve \(-1\). Si salió antes, devolvió un índice con \(A[\mathrm{mid}] = x\).

En el 14 la conclusión es la tercera fila: la comparación igual devuelve 4. En el 12 la conclusión es el intervalo vacío.

### Potencial

\(\Phi = hi - lo\). Es un entero \(\ge 0\), el largo del intervalo que el invariante todavía no descartó.

*Inicialización.* \(\Phi = n\). En el ejemplo, 7.

*Mantenimiento.* En una vuelta que no acierta, sea \(L = \Phi \ge 1\) y \(\mathrm{mid} = lo + \lfloor L/2 \rfloor\).

- Si \(A[\mathrm{mid}] < x\), el largo nuevo es \(hi - (\mathrm{mid}+1) = L - \lfloor L/2 \rfloor - 1 = \lfloor (L-1)/2 \rfloor\).
- Si \(A[\mathrm{mid}] > x\), el largo nuevo es \(\mathrm{mid} - lo = \lfloor L/2 \rfloor\).

En los dos casos el largo nuevo es \(\le \lfloor L/2 \rfloor\), y eso es menor que \(L\). La vuelta del 14 que ve el 11 deja \(\lfloor 7/2 \rfloor = 3\). La que ve el 17 deja \(\lfloor 3/2 \rfloor = 1\). Si la comparación es igual, la búsqueda ya terminó.

*Conclusión.* \(\Phi\) empieza en \(n\) y se mantiene \(\ge 0\). Cada vuelta que sigue lo baja, así que el ciclo termina. Además, tras \(k\) comparaciones fallidas, \(\Phi \le \lfloor n / 2^k \rfloor\). Con \(k = \lfloor \log_2 n \rfloor\) queda \(\Phi \le 1\): si \(2^k \le n \le 2^{k+1}-1\), entonces \(\lfloor n/2^k \rfloor \le 1\). La comparación siguiente encuentra \(x\) o deja el intervalo vacío. El total es a lo sumo \(k+1\).

Ese \(k+1\) es \(\lceil \log_2(n+1) \rceil\). Con \(2^k \le n \le 2^{k+1}-1\), el número \(n+1\) cae entre \(2^k+1\) y \(2^{k+1}\), y el techo de su logaritmo es \(k+1\). Para \(n = 7\), \(k = 2\) y la cota es 3, que es lo que gastaron el 14, el 12 y el 21.

El \(+1\) de \(lo = \mathrm{mid}+1\) es lo que hace bajar el potencial. El ejercicio 7 de la conferencia 3 lo cambia por \(lo = \mathrm{mid}\). En este mismo arreglo, buscando 21, `busqueda.py` corta esa variante a 8 comparaciones. El largo hace \(7 \to 4\), \(4 \to 2\), \(2 \to 1\) y después \(1 \to 1\): en \([6, 7)\) el medio es la propia casilla 6, \(20 < 21\), y \(lo\) se queda en 6. El potencial deja de bajar y esa búsqueda no termina. Con el \(+1\), el 21 hace \(7 \to 3 \to 1 \to 0\) y devuelve \(-1\) en 3 comparaciones.

### Costo

En el peor caso la búsqueda hace \(\lceil \log_2(n+1) \rceil\) comparaciones de tres vías. Es peor caso de una búsqueda: el 11 paga 1 y el 14 paga 3, y ninguna búsqueda de este algoritmo pasa de ese techo. La memoria extra es un número fijo de índices.

Medido contra \(n\), el largo del arreglo, son \(O(\log n)\) comparaciones. El algoritmo es polinomial en \(n\).

`busqueda.py` no sortea. Para cada \(n\) de 1 a 64 mide las \(n\) claves y los \(n+1\) huecos de un arreglo creciente, y el máximo es la cota. Volver a ejecutarlo imprime esta tabla.

| \(n\) | peor caso | \(\lceil \log_2(n+1) \rceil\) |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 2 | 2 |
| 4 | 3 | 3 |
| 7 | 3 | 3 |
| 8 | 4 | 4 |
| 15 | 4 | 4 |
| 16 | 5 | 5 |
| 31 | 5 | 5 |
| 32 | 6 | 6 |
| 64 | 7 | 7 |

![A la izquierda, el largo al buscar 14: 7, 3 y 1. A la derecha, el peor caso medido para n de 1 a 32 cae sobre ⌈log₂(n+1)⌉. El punto n = 7 es el caso de arriba, con 3 comparaciones.](comparaciones.png)

### Cota de información

Hay \(n+1\) respuestas que el algoritmo tiene que poder dar: el índice \(0\), el \(1\), …, el \(n-1\), o que la clave no está. Es la cuenta de la sección 3 de la conferencia 5. Comparar con una casilla se queda con una de esas respuestas si acierta, y si no, reparte el resto en dos. El adversario no responde «igual». Responde el lado con más casillas.

La cota sale por inducción en el largo. Con 0 casillas ya se sabe que no está, y \(\lceil \log_2 1 \rceil = 0\). Con \(n \ge 1\), a un lado de la casilla elegida quedan \(L\) elementos y al otro \(R\), con \(L+R = n-1\). El lado grande tiene \(m \ge \lceil (n-1)/2 \rceil\) casillas, y conserva esas casillas más la respuesta «no está». Por inducción cuesta al menos \(\lceil \log_2(m+1) \rceil\) comparaciones más, y \(m+1 \ge \lceil (n+1)/2 \rceil\), así que el total es al menos

\[
1 + \lceil \log_2 \lceil (n+1)/2 \rceil \rceil = \lceil \log_2(n+1) \rceil.
\]

En el 14 esa cuenta es el otro lado de la tabla: se abre con 8 respuestas y cada comparación fallida deja la mitad, 4 y después 2. Tres comparaciones bajan de 8 a una respuesta. El algoritmo también hace 3, que es el techo. La cota del algoritmo y la cota de información son el mismo número, así que la búsqueda binaria es óptima en el modelo de comparaciones.

`busqueda.html` abre en este arreglo y en el 14. Cada paso es una fila de la tabla: el intervalo, el largo y las respuestas abiertas. El 12, el 11 y el 21 usan los mismos enteros. El botón del \(lo = \mathrm{mid}\) recorre el atasco del 21 y se detiene cuando el largo se queda en 1.
