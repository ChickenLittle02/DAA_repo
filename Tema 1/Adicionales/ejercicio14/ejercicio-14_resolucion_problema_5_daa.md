# Examen Final DAA - Pregunta Larga: Área Máxima en un Histograma

---

## 1. Definición Formal del Problema

Dado un arreglo $H = [h_1, h_2, \dots, h_n]$ de $n$ enteros no negativos en el modelo **RAM / Word RAM** (donde cada índice y altura cabe en una palabra de memoria de $w = \Omega(\log n)$ bits), cada elemento $h_i$ representa la altura de una barra vertical de ancho $1$ en la posición $i \in \{1, \dots, n\}$.


![Ejemplo de histograma](histograma1.1.jpeg)


Un **rectángulo válido** delimitado por los índices $(l, r)$ con $1 \le l \le r \le n$ tiene un ancho $W(l, r) = r - l + 1$ y una altura acotada por la barra más baja en dicho intervalo:
$$H_{min}(l, r) = \min_{l \le k \le r} \{ h_k \}$$


El área de este rectángulo viene dada por la función:
$$A(l, r) = (r - l + 1) \cdot \min_{l \le k \le r} \{ h_k \}$$

![Ejemplo de histograma con rectángulo](histograma2.jpeg)
ARREGLAR: en esta foto hacer que las barras queden consecutivas una de otra, no con un espacio intermedio, que cada barra empiece en el estremo derecho de la anterior y quisiera que me quitaras el rectángulo máximo señalado en amarillo, quiero que me dejes solo la explicación del cálculo para el rectángulo en verde de la derecha que usa las 3 últimas columnas 4, 5 y 6 y que me dejes el recuadro con toda la definicion del calculo del area de ese rectangulo

**Objetivo:** Determinar el área máxima posible entre todos los rectángulos válidos construibles en el histograma:
$$A^* = \max_{1 \le l \le r \le n} A(l, r)$$

![Ejemplo de histograma](histograma1.jpeg)

---

## 2. Descripción del Algoritmo (Pila Monótona Estricta)


## 2. Solución Inicial: Enfoque Cuadrático $O(n^2)$

Para encontrar el rectángulo de área máxima, una primera aproximación consiste en asumir que la barra $i$ (con altura $h_i$) es la barra más baja del rectángulo que queremos construir, de manera que surge la cuestión ¿cuánto podemos extender este rectángulo hacia los lados?
* **Hacia la izquierda:** Podemos avanzar siempre que encontremos barras con altura mayor o igual a $h_i$. Nos detenemos en el instante en que encontramos la primera barra con altura estrictamente menor a $h_i$ pues si agregamos esa barra al conjunto entonces la altura del rectángulo disminuye. Llamemos a su índice $L_i$ (el *primer menor a la izquierda*).

ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior, marque la barra inicial que estamos tomando como referencia, una flecha hacia la izquierda y la barra donde se detiene el rectangulo por ser una barra extrictamente menor a h_i

* **Hacia la derecha:** De forma simétrica, avanzamos mientras las barras tengan altura mayor o igual a $h_i$, deteniéndonos en la primera barra cuya altura sea estrictamente menor a $h_i$. Llamemos a su índice $R_i$ (el *primer menor a la derecha*).

ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior

De este modo, el rectángulo más ancho posible que tiene altura exacta $h_i$ abarca estrictamente el intervalo abierto $(L_i, R_i)$, lo que equivale al intervalo cerrado $[L_i + 1, R_i - 1]$. Su ancho viene dado por:
$$W_i = (R_i - 1) - (L_i + 1) + 1 = R_i - L_i - 1$$

Y su área máxima asociada es:
$$A_i = h_i \cdot (R_i - L_i - 1)$$


**Complejidad de esta idea:**
Para cada una de las $n$ barras, realizar una búsqueda lineal hacia la izquierda para hallar $L_i$ y hacia la derecha para hallar $R_i$ toma en el peor caso $O(n)$ operaciones (por ejemplo, si todas las barras tienen la misma altura o están ordenadas de forma creciente). Al repetir este proceso para las $n$ barras, el tiempo total de ejecución es $\Theta(n^2)$ con espacio auxiliar $O(1)$.

---

## 3. Transición a la Solución Óptima Lineal $O(n)$

El cuello de botella del algoritmo $O(n^2)$ radica en que repetimos comparaciones innecesarias al buscar $L_i$ y $R_i$ desde cero para cada barra. Observemos qué ocurre cuando recorremos el histograma de izquierda a derecha:

1. **Mientras las alturas crecen ($h_1 \le h_2 \le \dots \le h_k$):**
   No podemos calcular todavía el área máxima de ninguna de estas barras, porque no sabemos hasta dónde se extenderán por la derecha (su límite $R_i$ aún no ha aparecido). Sin embargo, para cualquier barra $k$ en esta secuencia creciente, ya conocemos su límite izquierdo $L_k$: es simplemente la barra inmediatamente anterior en la secuencia creciente.

ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior

2. **Cuando aparece una barra más baja ($h_i < h_k$):**
   En el momento en que encontramos una barra $i$ más baja que la barra $k$ anterior, **hemos descubierto el límite derecho $R_k = i$** para la barra $k$ (y para cualquier otra barra previa que también sea más alta que $h_i$). 
   * Como ya sabíamos cuál era su límite izquierdo $L_k$ y acabamos de encontrar su límite derecho $R_k$, **ya tenemos toda la información necesaria para calcular el área máxima de la barra $k$**.

   ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior



   * Una vez calculada su área, la barra $k$ deja de ser útil para el futuro: cualquier rectángulo posterior que intente cruzar hacia la izquierda chocará primero con la nueva barra $i$ (que es más baja que $k$), por lo que $k$ nunca volverá a ser el límite izquierdo de nadie. Podemos descartarla para siempre.


   ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior

**La estructura de datos ideal:**
Necesitamos almacenar los índices de las barras cuya área aún no hemos resuelto, manteniéndolas en orden estrictamente creciente de altura. Cuando llega una barra más baja, resolvemos y descartamos las barras más altas desde la más reciente hasta la más antigua. Este comportamiento LIFO (*Last-In, First-Out*) corresponde exactamente a una **Pila Monótona Creciente**.

Como cada barra entra a la pila exactamente una vez y sale como máximo una vez, el número total de operaciones de inserción (`push`) y extracción (`pop`) es a lo sumo $2n$, reduciendo la complejidad temporal a **$O(n)$**.

---

## 4. Pseudocódigo y Explicación Intuitiva

```python
def area_maxima_histograma(H: list[int]) -> int:
    n = len(H)
    stack = []  # Pila que almacena índices
    max_area = 0

    for i in range(n + 1):
        # Elemento centinela al final con altura 0 para vaciar la pila
        current_height = 0 if i == n else H[i]

        while stack and H[stack[-1]] > current_height:
            top_idx = stack.pop()
            height = H[top_idx]
            # Si la pila queda vacía, el límite izquierdo llega hasta el inicio (índice 0)
            width = i if not stack else (i - stack[-1] - 1)
            max_area = max(max_area, height * width)

        stack.append(i)

    return max_area
```

### ¿Cómo funciona paso a paso?

Para entender el código de forma sencilla, imagina que la pila (`stack`) es una **sala de espera** donde guardamos los índices de las barras que están "en pausa", esperando encontrar una barra más baja a su derecha que les ponga un límite.

1. **La regla de la sala de espera (Pila creciente):**
   Recorremos el histograma de izquierda a derecha (índice `i`). Solo permitimos que una barra entre a la pila si es más alta (o igual) que la última que entró (`H[stack[-1]] <= current_height`). Así garantizamos que dentro de la pila las alturas siempre van en aumento.

      ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior

2. **El momento de calcular el área (El ciclo `while`):**
   Si la barra actual `i` es **más baja** que la barra que está en el tope de la pila (`H[stack[-1]] > current_height`), significa que la barra del tope ya no puede seguir extendiéndose hacia la derecha: su pared derecha es el índice `i`.

      ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior

   * Sacamos ese índice de la pila (`top_idx = stack.pop()`) y tomamos su altura (`height = H[top_idx]`).
   * **¿Cuál es su ancho (`width`)?** 
     * Su límite derecho es `i` (donde estamos parados ahora).
     * Su límite izquierdo es el elemento que quedó justo debajo de él en la pila (`stack[-1]`), porque al estar ordenada de forma creciente, ese elemento es garantizadamente la primera barra más baja a su izquierda. Por tanto, el ancho es `i - stack[-1] - 1`.

   ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior

     * *Caso especial:* Si al sacar `top_idx` la pila queda completamente vacía (`not stack`), significa que no había ninguna barra más baja a su izquierda; es decir, el rectángulo pudo extenderse hasta el mismísimo inicio del histograma (índice `0`), por lo que su ancho es simplemente `i`.
   * Calculamos `height * width` y actualizamos `max_area` si encontramos un nuevo récord. Este proceso se repite mientras la barra actual `i` siga siendo más baja que el nuevo tope de la pila.

3. **El truco del centinela (`i == n`):**
   ¿Qué pasa si al terminar de recorrer todo el arreglo aún quedan barras en la pila (por ejemplo, si el histograma tenía barras en orden creciente como `[1, 2, 3, 4]`)? Esas barras nunca encontraron una pared a su derecha.
   Para evitar escribir código repetido fuera del ciclo principal, el bucle `for` da un paso extra hasta `i = n` fingiendo que existe una barra fantasma de altura `0` (`current_height = 0`). Como `0` es menor que cualquier altura válida del histograma, este centinela fuerza a que el `while` se ejecute y vacíe toda la pila, calculando el área de las barras restantes usando `n` como su límite derecho.

      ARREGLAR: Insertar aquí una imagen que visualice el ejemplo anterior

---

## 3. Demostración de Correctitud

La correctitud del algoritmo se demuestra mediante la caracterización del óptimo y la mantención de un **Invariante de Ciclo** sobre la pila.

 Por definición, la altura de cualquier rectángulo válido en un intervalo $[l^*, r^*]$ está acotada por el mínimo de las alturas en dicho rango, es decir, coincide exactamente con la altura $h_k$ de al menos una barra $k \in [l^*, r^*]$. Asimismo, las barras adyacentes $l^* - 1$ y $r^* + 1$ (de existir) deben tener una altura estrictamente menor que $h_k$; de lo contrario, si alguna fuese mayor o igual a $h_k$, podríamos extender el intervalo incorporándola y mantener la misma altura, obteniendo un rectángulo de mayor área y contradiciendo la optimalidad de $A(l^*, r^*)$.

### Lema 1 (Caracterización del Rectángulo Óptimo)
*El rectángulo óptimo $A(l^*, r^*)$ tiene como altura la altura exacta de alguna barra $k \in [l^*, r^*]$. Además, la barra $l^*-1$ (si existe) y la barra $r^*+1$ (si existe) tienen alturas estrictamente menores que $h_k$.*



### Demostración del Invariante de Ciclo
Recordemos que la pila almacena los índices del array en que se encuentra cada columna
**Invariante:** Al inicio del ciclo exterior para cada índice $i$ ($0 \le i \le n$), los elementos almacenados en la pila `stack` $[s_0, s_1, \dots, s_m]$ cumplen:
1. **Monotonía Estricta de Índices:** $s_0 < s_1 < \dots < s_m < i$.
Es decir todos los índices almacenados en la pila cumplen estar almacenados en orden

Arreglar: Insertar una foto que visualice lo que se quiere mostrar aquí


2. **Monotonía Estricta de Alturas:** $H[s_0] < H[s_1] < \dots < H[s_m]$.
las alturas asociadas a esos índices almacenados en la pila cumplen estar en orden creciente

Arreglar: Insertar una foto que visualice lo que se quiere mostrar aquí

3. Para cualquier índice $s_j$ extraído de la pila durante el proceso con el índice actual $i$:
   * Su límite derecho exacto de extensión es $R_{s_j} = i - 1$ (ya que $H[i] < H[s_j]$).
   * Su límite izquierdo exacto de extensión es $L_{s_j} = s_{j-1} + 1$ (o $0$ si la pila se vacía).

duda: explicame que significa la afirmación anterior sobre los índices?? por que sus límites derechos e izquierdos exactos son esos??


**Inicialización ($i = 0$):** La pila está vacía. El invariante se cumple de forma trivial.

**Mantenimiento ($i \to i+1$):**
Si $H[i] > H[stack[-1]]$, el índice $i$ se inserta directamente, preservando la monotonía estricta de alturas e índices.


Si $H[i] < H[stack[-1]]$, el bucle `while` extrae $top\_idx = s_m$. Como $H[i] < H[s_m]$, la barra $i$ es la primera a la derecha que acota a $s_m$. Por la monotonía de la pila, la barra inmediatamente anterior en la pila $s_{m-1}$ es la primera a la izquierda estrictamente menor que $H[s_m]$. Por ende, el ancho máximo soportado a la altura $H[s_m]$ es $(i - 1) - (s_{m-1} + 1) + 1 = i - s_{m-1} - 1$. El algoritmo calcula la máxima área posible para la barra $s_m$. El bucle continúa hasta restaurar la propiedad $H[stack[-1]] < H[i]$, manteniendo el invariante.

Duda: Expl'icame esto con mas detalles por que se cumple lo anterior?? quien es H[stack[-1]]$??  quien es $top\_idx = s_m$.??
porque omo $H[i] < H[s_m]$ y por que esto trae como consecuencia la barra $i$ es la primera a la derecha que acota a $s_m$.
por que Por la monotonía de la pila, la barra inmediatamente anterior en la pila $s_{m-1}$ es la primera a la izquierda estrictamente menor que $H[s_m]$.??
por que el ancho máximo soportado a la altura $H[s_m]$ es $(i - 1) - (s_{m-1} + 1) + 1 = i - s_{m-1} - 1$.??
por que El algoritmo calcula la máxima área posible para la barra $s_m$.?? 
por que El bucle continúa hasta restaurar la propiedad $H[stack[-1]] < H[i]$, manteniendo el invariante.??

**Finalización ($i = n$):** El valor centinela $current\_height = 0$ fuerza la extracción de todos los elementos restantes en la pila. Se evalúan todas las barras $k \in \{1, \dots, n\}$ como candidatos a altura del rectángulo máximo local. Como el espacio de búsqueda se reduce exhaustiva e innecesariamente solo a las barras que delimitan máximos locales, el máximo global $A^*$ queda calculado correctamente. $\blacksquare$

explicame lo anterior, quien es el valor centinela?? por que El valor centinela $current\_height = 0$ fuerza la extracción de todos los elementos restantes en la pila.?? 
por que Se evalúan todas las barras $k \in \{1, \dots, n\}$ como candidatos a altura del rectángulo máximo local.??
por que Como el espacio de búsqueda se reduce exhaustiva e innecesariamente solo a las barras que delimitan máximos locales, el máximo global $A^*$ queda calculado correctamente.??
---

## 4. Análisis de Complejidad Amortizada (Conferencia 4)

Formalizaremos el análisis del tiempo de ejecución utilizando los métodos de **Contabilidad** y de la **Función de Potencial**.

### 4.1 Método de Contabilidad (Banquero)

Asignamos un costo real $\mathcal{O}(1)$ a cada operación elemental del procesador en el modelo RAM.

* **Costo Real de las Operaciones:**
  * `PUSH`: $1$ unidad de costo real.
  * `POP`: $1$ unidad de costo real.
  * Cálculo de área y comparación: $1$ unidad de costo real.

* **Esquema de Tarifas Amortizadas:**
  Cobramos una tarifa amortizada de $\hat{c}_i = 3$ créditos a cada elemento $i$ cuando se realiza su operación `PUSH` en la pila:
  * $1$ crédito paga la operación actual de `PUSH`.
  * $2$ créditos se guardan como **depósito en el elemento** depositado en la pila.

* **Justificación:**
  Cuando un elemento $k$ es extraído mediante `POP` dentro del bucle `while`:
  * Usamos $1$ crédito del depósito acumulado para pagar el costo real de la operación `POP`.
  * Usamos $1$ crédito del depósito acumulado para pagar los cálculos de área y actualización de `max_area`.

Dado que cada elemento es insertado en la pila exactamente **una vez** y extraído de la pila a lo sumo **una vez**, el crédito acumulado en el sistema nunca es negativo ($\sum \hat{c}_i \ge \sum c_i$).

Por tanto, el costo total amortizado para $n$ elementos es:
$$T_{total}(n) \le \sum_{i=0}^{n} \hat{c}_i = \sum_{i=0}^{n} 3 = 3(n + 1) = \mathcal{O}(n)$$

---

### 4.2 Método de la Función de Potencial

Definimos el estado de la estructura de datos en el paso $i$ como $D_i$ (el estado de la pila después de procesar el elemento $i$).

Definimos la **Función de Potencial** $\Phi: D \to \mathbb{R}_{\ge 0}$ como:
$$\Phi(D_i) = c \cdot |stack_i|$$
donde $|stack_i|$ es el número de elementos en la pila en el estado $i$, y $c > 0$ es una constante de costo operacional.

* **Propiedades de la Función de Potencial:**
  1. Estado inicial ($i = 0$): $\Phi(D_0) = \Phi(\emptyset) = 0$.
  2. Para todo estado $i > 0$: $|stack_i| \ge 0 \implies \Phi(D_i) \ge \Phi(D_0) = 0$.

* **Análisis del Costo Amortizado en la Iteración $i$:**
  Sea $k_i \ge 0$ la cantidad de operaciones `POP` ejecutadas en el bucle `while` durante la iteración $i$.

  * **Costo Real ($c_i$):**
    $$c_i = \mathcal{O}(1) \cdot (1 + k_i)$$
    (1 push más $k_i$ pops con sus respectivos cálculos).

  * **Cambio de Potencial ($\Delta \Phi_i$):**
    El tamaño de la pila cambia según: $|stack_i| = |stack_{i-1}| + 1 - k_i$.
    $$\Delta \Phi_i = \Phi(D_i) - \Phi(D_{i-1}) = c \cdot (|stack_i| - |stack_{i-1}|) = c \cdot (1 - k_i)$$

  * **Costo Amortizado ($\hat{c}_i$):**
    $$\hat{c}_i = c_i + \Delta \Phi_i = \mathcal{O}(1) + \mathcal{O}(1) \cdot k_i + c - c \cdot k_i$$

    Ajustando la constante $c$ del potencial para igualar el costo de procesamiento por `POP`:
    $$\hat{c}_i = \mathcal{O}(1) + c = \mathcal{O}(1)$$

* **Costo Total Acumulado:**
  $$\sum_{i=1}^{n+1} c_i = \sum_{i=1}^{n+1} \hat{c}_i - (\Phi(D_{n+1}) - \Phi(D_0))$$
  Dado que $\Phi(D_{n+1}) \ge 0$ y $\Phi(D_0) = 0$:
  $$\sum_{i=1}^{n+1} c_i \le \sum_{i=1}^{n+1} \hat{c}_i = \sum_{i=1}^{n+1} \mathcal{O}(1) = \mathcal{O}(n)$$

**Complejidad de Memoria:** La pila almacena a lo sumo $n+1$ índices, ocupando un espacio espacial estricto de $\mathcal{O}(n)$ palabras de memoria.

---

## 5. Cota Mínima Algorítmica ($\Omega(n)$)

Demostramos que cualquier algoritmo exacto que resuelva el problema del Área Máxima en un Histograma requiere un tiempo de $\Omega(n)$ en el peor caso.

### Demostración por Argumento de Información / Adversario

**Teorema:** *Todo algoritmo $A$ capaz de determinar el área máxima de un histograma de tamaño $n$ en el modelo de acceso aleatorio o comparaciones debe inspeccionar al menos $n$ elementos.*

**Prueba:**
Supongamos por contradicción que existe un algoritmo $A$ que reporta la solución correcta $A^*$ inspeccionando únicamente $k < n$ barras del histograma, omitiendo la inspección de la barra en la posición $j \in \{1, \dots, n\}$.

Sea una instancia $H_1$ donde todas las barras conocidas inspeccionadas tienen altura $1$. Como el algoritmo no inspecciona la barra $j$, asume un valor por defecto o concluye el área máxima basándose solo en los $k$ elementos. Si $H_1 = [1, 1, \dots, 1]$, el área máxima real es $n \cdot 1 = n$.

Un Adversario construye una segunda instancia $H_2$ idéntica a $H_1$ en todas las $k$ posiciones inspeccionadas por $A$, pero asigna a la barra no inspeccionada $j$ el valor:
$$h_j = M \quad \text{donde } M \gg n$$

* En la instancia $H_1$, la respuesta correcta es $A^*(H_1) = n$.
* En la instancia $H_2$, el rectángulo formado por la barra $j$ individual tiene un área $A(j, j) = 1 \cdot M = M > n$. Por lo tanto, $A^*(H_2) \ge M$.

Dado que el algoritmo $A$ no examinó el índice $j$, ejecuta exactamente las mismas operaciones y comparaciones para $H_1$ y $H_2$, por lo que debe responder la misma salida $A_{out}$ para ambos problemas.

* Si $A_{out} = n$, el algoritmo falla en $H_2$.
* Si $A_{out} \ge M$, el algoritmo falla en $H_1$.

Por contradicción, ningún algoritmo puede ser correcto sin examinar al menos los $n$ elementos del arreglo.

$$\implies T(n) = \Omega(n)$$

---

## 6. Conclusión de Optimalidad

1. El algoritmo de la pila monótona tiene una complejidad temporal superior acotada por $\mathcal{O}(n)$ demostrada mediante análisis amortizado (Potencial y Contabilidad).
2. La cota mínima absoluta para el problema es $\Omega(n)$.

Al coincidir asintóticamente la cota superior del algoritmo con la cota inferior del problema:
$$\mathcal{O}(n) = \Omega(n) \implies T(n) = \Theta(n)$$

Se demuestra que el algoritmo basado en pilas monótonas es **asintóticamente óptimo**.