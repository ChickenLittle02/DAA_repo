### Lema 1 (Caracterización del Rectángulo Óptimo)
*El rectángulo óptimo $A(l^*, r^*)$ tiene como altura la altura exacta de alguna barra $k \in [l^*, r^*]$. Además, la barra $l^*-1$ (si existe) y la barra $r^*+1$ (si existe) tienen alturas estrictamente menores que $h_k$.*

duda: por qué se cumple el Lema 1, demuéstramelo




¡Excelente pregunta! El **Lema 1** es la piedra angular teórica que valida por qué funciona el algoritmo de la pila monótona. Si no se cumpliera este lema, la estrategia de "fijar una altura y buscar sus límites máximos a izquierda y derecha" no tendría coartada matemática.

Vamos a demostrar el lema paso a paso con rigor formal (mediante demostración por contradicción).

---

## Demostración del Lema 1

El enunciado del lema se divide en dos partes que debemos demostrar:

1. La altura del rectángulo óptimo está determinada por la altura de alguna barra dentro de su propio intervalo.
2. Las barras inmediatamente exteriores ($l^* - 1$ y $r^* + 1$) son estrictamente menores que esa altura.

---

### Parte 1: La altura es la de una barra en el intervalo

Por definición, el área de un rectángulo delimitado por $(l^*, r^*)$ es:


$$A(l^*, r^*) = (r^* - l^* + 1) \cdot \min_{l^* \le k \le r^*} \{ h_k \}$$

* **Justificación:** Como el conjunto de alturas $\{h_l, h_{l+1}, \dots, h_r\}$ es un conjunto finito de números enteros no negativos, el operador $\min$ siempre alcanza su valor en al menos un índice $k$ dentro de ese mismo rango ($l^* \le k \le r^*$). Por lo tanto, la altura limitante del rectángulo es exactamente la altura de esa barra $h_k$.

---

### Parte 2: Las barras adyacentes son estrictamente menores ($h_{l^*-1} < h_k$ y $h_{r^*+1} < h_k$)

Demostraremos la condición de la izquierda por **reducción al absurdo** (la de la derecha se demuestra de forma completamente análoga).

1. **Hipótesis del Lema a negar:** Supongamos por un momento que el lema es falso para la izquierda. Es decir, existe una barra a la izquierda del rectángulo óptimo ($l^* - 1 \ge 1$) cuya altura **no** es estrictamente menor, sino que cumple que:

$$h_{l^*-1} \ge h_k$$


2. **Construcción de un rectángulo extendido:**
Consideremos ahora un nuevo rectángulo formado al expandir nuestro intervalo un espacio hacia la izquierda, es decir, el intervalo $[l^* - 1, r^*]$.
* **Ancho del nuevo rectángulo:**

$$W_{nuevo} = r^* - (l^* - 1) + 1 = (r^* - l^* + 1) + 1 = W(l^*, r^*) + 1$$



Es decir, el ancho aumentó exactamente en $1$ unidad.
* **Altura del nuevo rectángulo:**
La nueva altura mínima será:

$$H_{min}(l^* - 1, r^*) = \min(h_{l^*-1}, \min_{l^* \le j \le r^*} \{h_j\}) = \min(h_{l^*-1}, h_k)$$



Como por nuestra suposición absurda asumimos que $h_{l^*-1} \ge h_k$, el valor mínimo entre ambos sigue siendo $h_k$:

$$H_{min}(l^* - 1, r^*) = h_k$$




3. **La Contradicción:**
Calculemos el área de este nuevo rectángulo extendido:

$$A(l^* - 1, r^*) = W_{nuevo} \cdot H_{min}(l^* - 1, r^*) = (W(l^*, r^*) + 1) \cdot h_k$$



Como el ancho original era $W(l^*, r^*)$ y las alturas son no negativas ($h_k \ge 0$), se cumple que:

$$(W(l^*, r^*) + 1) \cdot h_k > W(l^*, r^*) \cdot h_k = A(l^*, r^*)$$



Esto demuestra que $A(l^* - 1, r^*) > A(l^*, r^*)$.
**Conclusión de la contradicción:** Encontramos un rectángulo con un área estrictamente mayor que el supuesto rectángulo óptimo $A(l^*, r^*)$. ¡Pero esto es una contradicción directa!, ya que habíamos definido $(l^*, r^*)$ como el rectángulo de **área máxima** (óptimo global).
4. **Resultado:** Por lo tanto, la suposición inicial era falsa. Obligatoriamente debe cumplirse que:

$$h_{l^*-1} < h_k$$



Un razonamiento idéntico aplicado al lado derecho nos garantiza que $h_{r^*+1} < h_k$. **$\blacksquare$**

---

### ¿Por qué es crucial este Lema para el algoritmo de la Pila Monótona?

Gracias a este lema, sabemos que **cada barra $h_k$ del histograma puede considerarse la "altura limitante" de un rectángulo máximo único**, el cual se extiende a la izquierda hasta encontrar la primera barra estrictamente menor y a la derecha hasta encontrar la siguiente barra estrictamente menor.

La pila monótona justamente detecta estos puntos de caída (cuando encuentra una barra menor que desestabiliza el orden creciente), permitiendo calcular de golpe los límites $L_i$ y $R_i$ para cada barra en tiempo lineal $\mathcal{O}(n)$.