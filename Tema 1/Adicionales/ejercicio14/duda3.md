### Demostración del Invariante de Ciclo
**Invariante:** Al inicio del ciclo exterior para cada índice $i$ ($0 \le i \le n$), los elementos almacenados en la pila `stack` $[s_0, s_1, \dots, s_m]$ cumplen:
1. **Monotonía Estricta de Índices:** $s_0 < s_1 < \dots < s_m < i$.

duda: Qu'e significa aqu'i monoton'ia estricta de índices?? y por qu'e se cumple??


2. **Monotonía Estricta de Alturas:** $H[s_0] < H[s_1] < \dots < H[s_m]$.

duda: Qué significa aquí monotonía estricta de alturas?? y por qué se cumple??

3. Para cualquier índice $s_j$ extraído de la pila durante el proceso con el índice actual $i$:
   * Su límite derecho exacto de extensión es $R_{s_j} = i - 1$ (ya que $H[i] < H[s_j]$).
   * Su límite izquierdo exacto de extensión es $L_{s_j} = s_{j-1} + 1$ (o $0$ si la pila se vacía).

duda: explicame que significa la afirmación anterior sobre los índices?? por que sus límites derechos e izquierdos exactos son esos??


**Inicialización ($i = 0$):** La pila está vacía. El invariante se cumple de forma trivial.

**Mantenimiento ($i \to i+1$):**
Si $H[i] > H[stack[-1]]$, el índice $i$ se inserta directamente, preservando la monotonía estricta de alturas e índices.

Duda: Expl'icame esto con mas detalles por que se cumple lo anterior??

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










¡Excelente nivel de análisis para un examen final de DAA! Vamos a desglosar **punto por punto, con total rigor técnico y al detalle**, todas tus dudas sobre el invariante de ciclo, el mantenimiento, el paso `while` y la fase de finalización con el centinela.

---

## 1. Monotonía Estricta en la Pila

### A. Monotonía Estricta de Índices: $s_0 < s_1 < \dots < s_m < i$

* **¿Qué significa?** Significa que los índices guardados en la pila siempre van de menor a mayor (de izquierda a derecha en el arreglo original) y el último índice almacenado es estrictamente menor que el índice actual $i$ que estamos explorando en el bucle.
* **¿Por qué se cumple?** Porque el bucle principal recorre los índices de izquierda a derecha ($i$ aumenta de uno en uno: $0, 1, 2, \dots$), y **únicamente insertamos índices al final de la pila** (`stack.append(i)`). Como cada índice que agregamos es estrictamente mayor que el anterior, la secuencia de índices en la pila está estrictamente ordenada de forma creciente.

### B. Monotonía Estricta de Alturas: $H[s_0] < H[s_1] < \dots < H[s_m]$

* **¿Qué significa?** Significa que si miramos las alturas de las barras cuyos índices están en la pila, **de abajo hacia arriba (desde la base de la pila $s_0$ hasta la cima $s_m$)**, las alturas son estrictamente crecientes: cada barra es más alta que la anterior.
* **¿Por qué se cumple?** Es el corazón del algoritmo. El bucle `while` se encarga rigurosamente de eliminar de la pila cualquier índice cuya altura sea **mayor o igual** que la de la barra actual `current_height`. Por lo tanto, cuando una barra sobrevive en la pila y se le permite entrar, está garantizado que es estrictamente más alta que la que tenía debajo.

---

## 2. Límites de Extensión Exactos para un Índice Extraído $s_j$

### ¿Qué significa la afirmación sobre los límites $R_{s_j} = i - 1$ y $L_{s_j} = s_{j-1} + 1$?

Significa que cuando sacamos un índice $s_j$ de la pila, podemos determinar con absoluta precisión matemática hasta dónde puede expandirse a la derecha y a la izquierda sin romper la regla de que $H[s_j]$ sea la altura mínima del rectángulo:

1. **Límite Derecho ($R_{s_j} = i - 1$):** El índice actual $i$ tiene una altura menor (`H[i] < H[s_j]`), lo que provocó que el bucle `while` expulsara a $s_j$. Como $H[i]$ es menor, la barra $s_j$ **no puede continuar** hacia la derecha más allá de $i - 1$. Su límite derecho exacto es justo la posición anterior a $i$.
2. **Límite Izquierdo ($L_{s_j} = s_{j-1} + 1$):** Debajo de $s_j$ en la pila se encuentra el índice $s_{j-1}$. Como la pila mantiene alturas estrictamente crecientes, la barra en $s_{j-1}$ es estrictamente más baja que $H[s_j]$ y se encuentra a la izquierda de $s_j$. Por lo tanto, $s_j$ puede extenderse hacia la izquierda hasta justo después de $s_{j-1}$, es decir, en el índice $s_{j-1} + 1$. (Si la pila queda vacía, significa que no hay ninguna barra menor a la izquierda, por lo que puede extenderse hasta el inicio absoluto, es decir, el índice $0$).

---

## 3. Detalle del Mantenimiento del Ciclo

### ¿Por qué se cumple cuando $H[i] > H[stack[-1]]$?

* Si la altura actual $H[i]$ es mayor que la altura de la barra que está en la cima (`stack[-1]`), **no se viola la monotonía de alturas**.
* Al hacer `stack.append(i)`, mantenemos la pila ordenada de forma estrictamente creciente tanto en índices como en alturas, preservando intacto el invariante para la siguiente iteración.

---

## 4. Desglose Profundo del Caso $H[i] < H[stack[-1]]$ (El Bucle `While`)

Vamos a responder a todas tus preguntas encadenadas sobre este bloque crítico:

* **¿Quién es `H[stack[-1]]`?**
Es la altura de la barra cuyo índice se encuentra actualmente en la **cima (top)** de la pila. `stack[-1]` denota el último elemento de la lista sin sacarlo.
* **¿Quién es `top_idx = s_m`?**
Es el índice que acabamos de extraer de la cima de la pila mediante `stack.pop()`. Le llamamos $s_m$ para denotar que era el elemento superior de la pila.
* **¿Por qué como $H[i] < H[s_m]$ esto trae como consecuencia que la barra $i$ es la primera a la derecha que acota a $s_m$?**
Porque el bucle `while` detiene sus extracciones justo en el momento en que encuentra un elemento menor o vacía la pila. Como $H[i]$ es estrictamente menor que $H[s_m]$, la barra $i$ es el **primer obstáculo por la derecha** que interrumpe la continuidad de una altura mayor o igual a $H[s_m]$.
* **¿Por qué la barra inmediatamente anterior en la pila ($s_{m-1}$) es la primera a la izquierda estrictamente menor que $H[s_m]$?**
Por la **monotonía estricta de la pila**. Sabíamos que debajo de $s_m$ estaba $s_{m-1}$, y por el invariante, su altura $H[s_{m-1}]$ era estrictamente menor que $H[s_m]$. Como eliminamos todos los elementos intermedios que eran mayores o iguales, $s_{m-1}$ se convierte inmediatamente en el soporte inferior izquierdo válido para $s_m$.
* **¿Por qué el ancho máximo soportado a la altura $H[s_m]$ es $(i - 1) - (s_{m-1} + 1) + 1 = i - s_{m-1} - 1$?**
* El límite derecho es $R = i - 1$.
* El límite izquierdo es $L = s_{m-1} + 1$.
* La fórmula del ancho para un intervalo cerrado $[L, R]$ es $(R - L + 1)$.
* Sustituyendo: $((i - 1) - (s_{m-1} + 1) + 1)$. Si simplificas algebraicamente esta expresión:
$i - 1 - s_{m-1} - 1 + 1 = \mathbf{i - s_{m-1} - 1}$. ¡Esa es exactamente la fórmula que usa el código!


* **¿Por qué el algoritmo calcula la máxima área posible para la barra $s_m$?**
Porque al conocer con rigor matemático su altura exacta ($H[s_m]$), su límite izquierdo máximo ($s_{m-1} + 1$) y su límite derecho máximo ($i - 1$), el rectángulo formado abarca todo el espacio posible donde $H[s_m]$ sigue siendo la barra más baja. Cualquier expansión mayor rompería la altura mínima; cualquier expansión menor desaprovecharía espacio.
* **¿Por qué el bucle continúa hasta restaurar la propiedad $H[stack[-1]] < H[i]$?**
Porque pueden haber **múltiples** barras acumuladas en la pila que sean más altas que $h_i$. El bucle debe limpiar todas ellas (calculando el área máxima de cada una) hasta que la cima de la pila vuelva a tener una altura estrictamente menor que $H[i]$, momento en el cual se restablece por completo el invariante de monotonía.

---

## 5. Fase de Finalización y el Valor Centinela

* **¿Quién es el valor centinela?**
Es un artificio lógico introducido en el rango del bucle (`for i in range(n + 1):`) donde en la última iteración ($i = n$), la altura asignada es artificialmente **`current_height = 0`**.
* **¿Por qué el valor centinela $current\_height = 0$ fuerza la extracción de todos los elementos restantes en la pila?**
Porque el valor $0$ es estrictamente menor que cualquier altura positiva de un histograma real. Al entrar con una altura de $0$, el bucle `while` evaluará que `H[stack[-1]] > 0`, lo cual obligará a sacar **todos** los índices que hayan quedado atrapados en la pila hasta dejarla completamente vacía.
* **¿Por qué se evalúan todas las barras como candidatos a rectángulos máximos locales?**
Porque al vaciar la pila por completo con la ayuda del centinela, nos aseguramos de que ninguna barra se quede sin procesar. Cada barra del arreglo original es forzada a actuar como la altura limitante de su propio rectángulo máximo extendido hasta los bordes finales.
* **¿Por qué al reducir el espacio de búsqueda a los delimitadores de máximos locales el resultado $A^*$ es correcto?**
Por el **Lema 1** que demostramos antes: el rectángulo óptimo global **siempre** está anclado a la altura de al menos una barra cuyos límites vecinos son estrictamente menores. Como la pila procesa exactamente esas barras de caída (máximos locales y puntos de cambio de pendiente), el área óptima global $A^*$ está garantizada de encontrarse entre los candidatos evaluados, logrando una complejidad perfecta de $\mathcal{O}(n)$.