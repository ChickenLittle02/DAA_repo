# Ejercicio 14 — Área máxima en un histograma

## Enunciado

Dado un histograma de \(n\) barras de ancho 1, hallar el rectángulo de mayor área que cabe bajo las barras.

Las alturas son enteros no negativos. En el modelo RAM cada índice y cada altura caben en una palabra. La barra \(i\), con \(1 \le i \le n\), tiene altura \(h_i\).

![El histograma de las figuras y de la página](histograma1.1.jpeg)

Un rectángulo sobre las columnas \(l\) a \(r\), con \(1 \le l \le r \le n\), tiene ancho \(r - l + 1\) y altura igual a la barra más baja del tramo:

$$A(l, r) = (r - l + 1) \cdot \min_{l \le k \le r} h_k.$$

En las fotos las columnas van numeradas del 1 al 6. El arreglo es \(H = [2, 1, 5, 6, 2, 3]\). En el código y en la página la misma barra de la izquierda es el índice 0: la de altura 5 es la columna 3 de la foto y el índice 2 del código.

Las tres últimas columnas de la foto, la 4, la 5 y la 6, tienen alturas 6, 2 y 3. El mínimo es 2 y el ancho es \(6 - 4 + 1 = 3\), así que

$$A(4, 6) = 3 \cdot 2 = 6.$$

En índices del código son las posiciones 3, 4 y 5. Ese rectángulo es válido. El de área máxima es otro.

![Cálculo de un rectángulo válido: columnas 4 a 6, área 6](histograma2.jpeg)

El objetivo es

$$A^* = \max_{1 \le l \le r \le n} A(l, r).$$

En este histograma \(A^* = 10\): las columnas 3 y 4 de la foto, alturas 5 y 6, ancho 2 y altura del rectángulo 5.

![El rectángulo de área 10](histograma1.jpeg)

## Solución

La página `visualizador_algoritmo_rea_m_xima_en_histograma.html` abre con este arreglo, en el caso **Clásico** del menú. Los índices de la traza son los de esa página. En cada extracción escribe el ancho, `i` si la pila queda vacía y `i − s − 1` si debajo quedó el índice `s`, y pinta en ámbar la fila de `current_height`. Al terminar dice cuántos rectángulos evaluó y cuántos intervalos hay, \(n(n+1)/2\).

Las alturas del ejemplo son positivas. Con esa hipótesis el centinela de altura 0 es menor que todas las barras y vacía la pila. Una barra de altura 0 tendría área 0: la comparación `>` del código no la saca cuando el centinela también vale 0, y el máximo no cambia. La traza y la página usan alturas positivas.

### El rectángulo de una sola barra

Fijada la barra \(i\), el rectángulo más ancho de altura exactamente \(h_i\) llega, por la izquierda, hasta la primera barra estrictamente menor, y lo mismo por la derecha. Si se incluyera esa barra menor, la altura del rectángulo bajaría. Llamo \(L_i\) al índice de la primera menor a la izquierda y \(R_i\) al de la primera menor a la derecha. El tramo útil es \([L_i + 1,\ R_i - 1]\), el ancho es \(R_i - L_i - 1\) y el área es \(h_i\) por ese ancho.

En el ejemplo, con índices del código, la barra de altura 6 es el índice 3. A su izquierda el índice 2 tiene altura 5, que es menor: \(L = 2\). A su derecha el índice 4 tiene altura 2, que es menor: \(R = 4\). El ancho es \(4 - 2 - 1 = 1\) y el área es 6. Es la misma cuenta que hará la pila cuando saque ese índice.

Buscar \(L_i\) y \(R_i\) desde cero, para cada una de las \(n\) barras, mira en el peor caso \(\Theta(n)\) casillas por barra. El total es \(\Theta(n^2)\). Pasa si las alturas vienen ordenadas de menor a mayor: cada búsqueda recorre todo lo que hay a un lado. La memoria auxiliar es \(O(1)\).

### La pila

Recorrer de izquierda a derecha evita repetir esas búsquedas. Mientras las alturas no bajan, el límite derecho todavía no apareció, y el límite izquierdo de cada barra es la anterior que quedó pendiente. Cuando llega una barra estrictamente más baja, el límite derecho de las que la superan es el índice actual: ya se puede calcular su área y descartarlas. La que llega más tarde choca antes con esta barra baja, así que la descartada no vuelve a ser límite izquierdo de nadie.

Esas pendientes se guardan en una pila, de la más antigua en el fondo a la más reciente en el tope. Los índices crecen. Las alturas no decrecen: una altura igual se queda, porque el `while` solo saca cuando el tope es estrictamente más alto. Sacar la más reciente primero es el orden de la pila.

Cada índice entra una vez y sale a lo sumo una vez. El número de `push` y de `pop` es a lo sumo \(2n\) más el centinela, y el tiempo queda en \(O(n)\). La cuenta con créditos y con potencial está más abajo.

### Código

```python
def area_maxima_histograma(H: list[int]) -> int:
    n = len(H)
    stack = []  # índices, alturas no decrecientes
    max_area = 0

    for i in range(n + 1):
        # i == n es el centinela. Con alturas positivas, 0 las saca a todas.
        current_height = 0 if i == n else H[i]

        while stack and H[stack[-1]] > current_height:
            top_idx = stack.pop()
            height = H[top_idx]
            # Pila vacía: el rectángulo llega hasta el índice 0.
            width = i if not stack else (i - stack[-1] - 1)
            max_area = max(max_area, height * width)

        stack.append(i)

    return max_area
```

`H[stack[-1]]` es la altura del tope. `top_idx` es el índice que se acaba de sacar. El ancho `i - stack[-1] - 1` usa el índice que quedó debajo, excluido por los dos extremos.

### El mismo histograma, barra por barra

\(H = [2, 1, 5, 6, 2, 3]\). La pila se escribe de izquierda a derecha, el fondo primero. Cada fila es un `push` o un `pop`. El rango es el de las columnas que entran en el rectángulo, en índices del código.

| i | altura | acción | pila después | rango | ancho | área | máximo |
|---|---|---|---|---|---|---|---|
| 0 | 2 | push 0 | [0] | | | | 0 |
| 1 | 1 | pop 0, altura 2 | [] | [0..0] | 1 | 2 | 2 |
| 1 | 1 | push 1 | [1] | | | | 2 |
| 2 | 5 | push 2 | [1, 2] | | | | 2 |
| 3 | 6 | push 3 | [1, 2, 3] | | | | 2 |
| 4 | 2 | pop 3, altura 6 | [1, 2] | [3..3] | 1 | 6 | 6 |
| 4 | 2 | pop 2, altura 5 | [1] | [2..3] | 2 | 10 | 10 |
| 4 | 2 | push 4 | [1, 4] | | | | 10 |
| 5 | 3 | push 5 | [1, 4, 5] | | | | 10 |
| 6 | 0 | pop 5, altura 3 | [1, 4] | [5..5] | 1 | 3 | 10 |
| 6 | 0 | pop 4, altura 2 | [1] | [2..5] | 4 | 8 | 10 |
| 6 | 0 | pop 1, altura 1 | [] | [0..5] | 6 | 6 | 10 |
| 6 | 0 | push 6 | [6] | | | | 10 |

El paso \(i = 4\) es el que parte la pila. Llega la altura 2.

Sale el índice 3, altura 6. Debajo quedó el índice 2. El ancho es \(4 - 2 - 1 = 1\): solo esa barra. El área es 6. A la izquierda, la altura 5 es menor que 6. A la derecha, la altura 2 es menor que 6. Es el \(L\) y el \(R\) de antes.

Sale después el índice 2, altura 5. Debajo quedó el índice 1, altura 1. El ancho es \(4 - 1 - 1 = 2\), el rango [2..3], alturas 5 y 6. El mínimo de ese tramo es 5, y \(5 \cdot 2 = 10\). El tope que queda tiene altura 1, que ya no es mayor que 2, y el `while` para. Entra el índice 4. El máximo queda en 10: las columnas 3 y 4 de la foto.

El centinela es la vuelta \(i = 6\), con `current_height = 0`. No es una barra del histograma. Como 0 es menor que 2, que 3 y que 1, el `while` sigue hasta vaciar la pila. El límite derecho de esas barras es 6, el índice que está justo después de la última. Salen tres áreas: 3, 8 y 6. Ninguna pasa de 10. El 8 es el tramo [2..5], alturas 5, 6, 2 y 3, mínimo 2 y ancho 4. El `push` final mete el índice 6 y el algoritmo termina.

La página hace estos mismos `pop` y estas mismas áreas en el caso **Clásico**.

El menú **Caso** recorre, además, los arreglos de `Ideas.txt`. En cada uno la frase de arriba dice qué mirar.

- **Ascendente**, \([1, 2, 3, 4, 5]\). El histograma entero y la última barra valen 5. El máximo es 9, el tramo [2..4] a altura 3, y sale cuando el centinela vacía la pila.
- **Pico**, \([1, 2, 3, 4, 5, 10]\). La columna de 10 vale 10 ella sola. El máximo es 12, y hay dos rectángulos con esa área: [3..5] a altura 4 y [2..5] a altura 3.
- **Meseta**, \([1, 2, 2, 2]\), y **Meseta cerrada**, \([1, 2, 2, 2, 1]\). Las alturas iguales no se sacan entre sí. El máximo es 6, el tramo [1..3]. Es el empate de la demostración.
- **Corte en 3, en 2 y en 1**: \([1, 2, 3, 4, 3]\), \([1, 2, 3, 4, 2]\) y \([1, 2, 3, 4, 1]\). La barra nueva saca solo el prefijo que la supera. En el corte en 1 hay dos rectángulos de área 6.
- **Dos máximos**, \([8, 2, 8]\). Las dos barras de 8 valen 8. El rectángulo del medio vale 6. La página se queda con los dos.
- **Descendente**, \([6, 5, 4, 3, 2, 1]\). Cada barra saca a la anterior y, como la pila queda vacía, el ancho es \(i\). El máximo es 12, en [0..2] y en [0..3]. La barra de 6, sola, vale 6.

El caso **Aleatorio** usa la semilla 20261114 y, al volver a elegirlo, repite el mismo arreglo.

### Correctitud

La altura de un rectángulo sobre \([l^*, r^*]\) es el mínimo del tramo, así que coincide con la altura \(h_k\) de alguna barra \(k\) de ese tramo. Las vecinas de afuera, \(l^* - 1\) y \(r^* + 1\) si existen, son estrictamente más bajas que \(h_k\). Si una fuera mayor o igual, se podría alargar el intervalo sin bajar la altura, y el área crecería.

**Lema.** El rectángulo óptimo tiene por altura la de alguna barra \(k\) de su tramo, y las barras justo afuera, si existen, son estrictamente más bajas que \(h_k\).

El algoritmo no mira todos los rectángulos. Mira uno por barra: el que se calcula al sacarla. El lema dice que el óptimo es uno de esos.

**Invariante.** Al empezar la iteración \(i\), con \(0 \le i \le n\), la pila guarda índices \(s_0 < s_1 < \dots < s_m\), todos menores que \(i\), y

$$H[s_0] \le H[s_1] \le \dots \le H[s_m].$$

Para cada \(s_j\) de la pila, toda barra \(k\) con \(s_j < k < i\) cumple \(H[k] \ge H[s_j]\). Si alguna hubiera sido estrictamente menor, habría sacado a \(s_j\) al llegar.

Los índices son estrictos porque cada \(i\) se agrega una vez, al final, y el bucle avanza de izquierda a derecha. Las alturas no tienen por qué serlo: el `while` compara con `>`, y una altura igual no saca al tope.

**Inicialización.** En \(i = 0\) la pila está vacía.

**Mantenimiento.** Sea \(h\) la altura actual: \(H[i]\), o 0 si \(i = n\).

Si la pila está vacía, el `while` no saca nada y se hace `push(i)`. Queda un solo índice. Si \(H[s_m] \le h\), tampoco hay extracciones: entra \(i\), que es mayor que los índices ya guardados, con altura mayor o igual que la del tope. Las alturas siguen sin decrecer. Entre el tope e \(i\) no hay otras barras, porque el tope es el índice de la vuelta anterior.

Si \(H[s_m] > h\), el `while` saca el tope. Llamo \(t\) a ese índice y \(s\) al que queda debajo, si queda alguno. \(H[t]\) es la altura del rectángulo.

El límite derecho es \(i\). Por el invariante, toda barra entre \(t\) e \(i\) tiene altura al menos \(H[t]\), y \(h < H[t]\). Entonces \(i\) es la primera posición a la derecha de \(t\) con una barra estrictamente más baja. El rango llega hasta \(i - 1\).

El límite izquierdo es el índice que queda en el tope. Las barras entre \(s\) y \(t\) ya salieron. Si una de ellas, \(u\), tuviera altura menor que \(H[t]\), el `while` no la habría sacado al entrar \(t\), porque solo saca alturas estrictamente mayores. Esa \(u\) seguiría debajo de \(t\), y el vecino izquierdo de \(t\) sería \(u\), no \(s\). Como el vecino es \(s\), toda barra entre \(s\) y \(t\) tiene altura al menos \(H[t]\). Junto con las que hay entre \(t\) e \(i\), el tramo \((s,\ i)\) tiene mínimo al menos \(H[t]\). El ancho que escribe el código es

$$i - s - 1 = (i - 1) - (s + 1) + 1,$$

el número de columnas de \(s + 1\) a \(i - 1\). En el paso \(i = 4\), al sacar el índice 2, \(s = 1\) y el ancho es \(4 - 1 - 1 = 2\).

Si al sacar \(t\) la pila queda vacía, no hay barra pendiente a la izquierda. El ancho es \(i\): el tramo empieza en 0. Es el pop del índice 1 con el centinela, ancho 6.

\(H[s] \le H[t]\), porque las alturas de la pila no decrecen.

- Si \(H[s] < H[t]\), \(s\) es la primera barra estrictamente menor a la izquierda de \(t\). El ancho de este pop es el tramo máximo de altura \(H[t]\).
- Si \(H[s] = H[t]\), las dos barras tienen la misma altura y el rectángulo de este pop se detiene en \(s\). La barra igual de la izquierda sigue en la pila. Cuando ella salga, su ancho incluye a \(t\).

El `while` sigue mientras el tope sea estrictamente más alto que \(h\). Al parar, el tope que queda tiene altura menor o igual que \(h\), o la pila está vacía. El `push(i)` deja otra vez las alturas no decrecientes.

**El empate.** \(H = [1, 2, 2, 2]\) no aparece en el histograma de arriba. Las tres alturas 2 no se sacan entre sí: `2 > 2` es falso. La pila llega al centinela como \([0, 1, 2, 3]\).

| i | altura | acción | pila después | rango | ancho | área | máximo |
|---|---|---|---|---|---|---|---|
| 0 | 1 | push 0 | [0] | | | | 0 |
| 1 | 2 | push 1 | [0, 1] | | | | 0 |
| 2 | 2 | push 2 | [0, 1, 2] | | | | 0 |
| 3 | 2 | push 3 | [0, 1, 2, 3] | | | | 0 |
| 4 | 0 | pop 3, altura 2 | [0, 1, 2] | [3..3] | 1 | 2 | 2 |
| 4 | 0 | pop 2, altura 2 | [0, 1] | [2..3] | 2 | 4 | 4 |
| 4 | 0 | pop 1, altura 2 | [0] | [1..3] | 3 | 6 | 6 |
| 4 | 0 | pop 0, altura 1 | [] | [0..3] | 4 | 4 | 6 |
| 4 | 0 | push 4 | [4] | | | | 6 |

Al sacar el índice 3, debajo está el 2 y las dos alturas valen 2. El ancho es 1. Al sacar el índice 1, debajo está el 0, de altura 1, que sí es menor. El ancho es 3, el rango [1..3], área 6. Ese es el máximo: la meseta de los tres 2. El área 4 del índice 0 es todo el histograma a altura 1.

**Finalización.** En \(i = n\) la altura actual es 0. Con alturas positivas, toda barra que siga en la pila cumple \(H[s_j] > 0\), y el `while` la saca. Cada índice de \(0\) a \(n - 1\) entró una vez y sale una vez. El área guardada en ese pop es un rectángulo válido de altura igual a esa barra.

El lema dice que el óptimo usa la altura de alguna de sus barras, con vecinas de afuera estrictamente más bajas. Si varias barras del tramo tienen esa altura mínima, la de más a la izquierda es la que, al salir, tiene debajo una barra estrictamente más baja. Su ancho cubre el tramo del lema. El máximo de las áreas calculadas es \(A^*\).

## Costo amortizado

El \(O(n)\) de contar pushes y pops se escribe con los dos métodos de la conferencia 4. El modelo es el RAM: un push, un pop y el cálculo del área cuestan tiempo constante cada uno.

### Contabilidad

El costo real es 1 por `push`, 1 por `pop` y 1 por calcular el área y actualizar `max_area`.

A cada índice se le cobran 3 créditos en su `push`:

- 1 paga el `push`;
- 2 quedan depositados en ese índice.

Al hacer `pop`, 1 crédito del depósito paga la extracción y el otro paga el cálculo del área. Cada índice entra una vez y sale a lo sumo una vez, así que el depósito no se vuelve negativo: la suma de los créditos es al menos el costo real.

El bucle hace un `push` por cada \(i\) de 0 a \(n\), centinela incluido:

$$T(n) \le \sum_{i=0}^{n} 3 = 3(n + 1) = O(n).$$

### Potencial

Después de procesar el índice \(i\), sea \(D_i\) el estado de la pila y

$$\Phi(D_i) = c \cdot |\mathrm{stack}_i|,$$

con \(c > 0\) constante. Al empezar, la pila está vacía y \(\Phi = 0\). En cualquier estado posterior el tamaño es al menos 0, así que \(\Phi \ge 0\).

En la iteración \(i\) hay un `push` y \(k_i \ge 0\) extracciones. El costo real es

$$c_i = a(1 + k_i),$$

donde \(a\) es el costo constante de un push o de un pop con su cálculo de área. El tamaño pasa de \(|\mathrm{stack}|\) a \(|\mathrm{stack}| + 1 - k_i\), y

$$\Delta\Phi_i = c(1 - k_i).$$

El costo amortizado es

$$\hat c_i = a + a k_i + c - c k_i.$$

Con \(c = a\) los términos en \(k_i\) se cancelan y \(\hat c_i = 2a\), constante.

Hay \(n + 1\) iteraciones, de \(i = 0\) a \(i = n\). Como \(\Phi\) empieza en 0 y termina en un valor al menos 0,

$$\sum c_i = \sum \hat c_i - (\Phi_{\mathrm{final}} - \Phi_0) \le \sum \hat c_i = O(n).$$

La pila guarda a lo sumo \(n + 1\) índices: \(O(n)\) palabras.

## Cota mínima, \(\Omega(n)\)

Cualquier algoritmo correcto tiene que leer las \(n\) barras.

Supongamos que un algoritmo \(A\) responde sin mirar la barra \(j\), y que mira las otras \(k < n\). Sobre el histograma de todas las alturas iguales a 1, el área es \(n\). Un adversario deja esas \(k\) barras como \(A\) las vio y pone en \(j\) una altura \(M > n\). El rectángulo de esa sola barra ya tiene área \(M\).

\(A\) ejecutó las mismas lecturas en los dos histogramas, así que escribe la misma salida. Si escribe \(n\), falla en el segundo. Si escribe un número al menos \(M\), falla en el primero. Tiene que haber leído las \(n\) posiciones.

$$T(n) = \Omega(n).$$

## Conclusión

La pila hace \(O(n)\) operaciones, por la contabilidad y por el potencial. Cualquier algoritmo correcto hace \(\Omega(n)\), porque tiene que leer las \(n\) barras. Las dos cotas coinciden:

$$T(n) = \Theta(n).$$

En el modelo de estas cotas el algoritmo es óptimo.
