2. **Φ final = Φ inicial, exactamente.** Y no por casualidad: al terminar la ronda el árbol vuelve a ser **literalmente `camino(n)`**, el mismo árbol de partida, verificado comparando la forma nodo por nodo. Por eso repetir la ronda cuesta exactamente lo mismo, igual que con subir a la raíz: medido para tres rondas seguidas, 4.16 / 4.16 / 4.16 con n = 100, 4.33 / 4.33 / 4.33 con n = 400 y 4.39 / 4.39 / 4.39 con n = 1 600. La diferencia entre las dos heurísticas no es que una converja a un árbol bueno, es cuánto cuesta cada vuelta del ciclo.

**¿Es ajustada la cota? No.** La cota es O(n log n) y el costo real es Θ(n): sobra un factor log n, y la columna "razón cota/medido" lo confirma creciendo como log n (5.0, 5.7, 6.2, 6.9, 7.5, 8.2 mientras n va de 100 a 3 200).

duda: Por  qué La cota es O(n log n) y el costo real es Θ(n)?? y por qué la columna razón cota/medido lo confirma?? que es lo que muestra la razon cota/medido, si es posible dime para esos casos de la tabla cual es la cota y qué es lo medido?? 


















### 1. ¿Qué es "la cota" y qué es "lo medido" en la tabla?

Para cualquier fila de la tabla, ambos valores representan el **costo total de rotaciones para la ronda completa de $n$ accesos**, pero obtenidos de dos maneras distintas:

* **Lo medido (Columna `rotaciones (total)`):** Es el costo real exacto que ocurrió al ejecutar el algoritmo en Python (`splay_in_order.py`). Por ejemplo, para $n = 100$, el programa contó exactamente **$416$ rotaciones**.
* **La cota (Columna `cota del lema`):** Es el techo máximo teórico que predice el Lema de Acceso visto en clase usando la fórmula del peor caso para la suma amortizada:

$$\text{Cota} = n(3\log_2 n + 1)$$



*(Nota: en esta tabla específica de tu material, el autor calculó la columna `cota del lema` usando solo la suma amortizada $\sum \hat{c}_i = n(3\log_2 n + 1)$, sin sumarle $\Phi_0$, probablemente porque $\Phi_0 - \Phi_n = 0$ al ser $\Phi_{\text{final}} = \Phi_{\text{inicial}}$).*

Podemos verificar la fórmula exacta de la tabla con dos ejemplos:

* **Para $n = 100$:**
* **Medido:** $416$ rotaciones.
* **Cota:** $100 \times (3\log_2(100) + 1) \approx 100 \times (3 \times 6.6438 + 1) = 100 \times 20.931 = \mathbf{2\,093}$.


* **Para $n = 3\,200$:**
* **Medido:** $14\,100$ rotaciones.
* **Cota:** $3\,200 \times (3\log_2(3\,200) + 1) \approx 3\,200 \times (3 \times 11.6438 + 1) = 3\,200 \times 35.931 = \mathbf{114\,981}$.



---

### 2. ¿Por qué la cota es $O(n \log n)$ y el costo real es $\Theta(n)$?

* **La cota es $O(n \log n)$** porque la fórmula teórica multiplica los $n$ accesos por un costo máximo de $(3\log_2 n + 1)$ cada uno. Al multiplicarlos, obtienes $3n \log_2 n + n$, cuyo término dominante crece como **$n \log n$**. El lema asume de forma pesimista que *cada* acceso puede ser tan caro como $\log n$.
* **El costo real es $\Theta(n)$** porque, en la realidad del algoritmo, solo el primer acceso (a la clave $1$) es caro ($n-1$ rotaciones). Al subir el $1$ a la raíz, el árbol se reorganiza en pares de forma que los $n-1$ accesos siguientes cuestan muy pocas rotaciones cada uno. Al sumar todos los accesos, el costo total crece de forma estrictamente lineal respecto a $n$ (aproximadamente $4.41 \cdot n$).

---

### 3. ¿Qué muestra la columna `razón cota/medido` y por qué confirma que "sobra un factor $\log n$"?

La columna **`razón cota/medido`** es literalmente la división entre los dos números anteriores:

$$\text{Razón} = \frac{\text{Cota del lema}}{\text{Rotaciones medidas}}$$

Por ejemplo:

* Para $n = 100$: $\frac{2\,093}{416} \approx \mathbf{5.0}$ (la teoría sobreestima la realidad por un factor de 5).
* Para $n = 3\,200$: $\frac{114\,981}{14\,100} \approx \mathbf{8.2}$ (la teoría sobreestima la realidad por un factor de 8.2).

**¿Por qué esto demuestra matemáticamente que sobra un factor $\log n$?**

Si haces el cociente asintótico entre la función de la cota y la función del costo real:

$$\frac{\text{Cota}}{\text{Costo real}} = \frac{\Theta(n \log n)}{\Theta(n)} = \frac{c_1 \cdot n \log_2 n}{c_2 \cdot n} = \left(\frac{c_1}{c_2}\right) \log_2 n = \Theta(\log n)$$

1. **Si la cota fuera ajustada ($\Theta$):** La cota y el costo real crecerían al mismo ritmo. Al dividir uno entre otro, los términos de $n$ se cancelarían y la razón se mantendría **constante** (por ejemplo, siempre alrededor de $5.0$, sin importar qué tan grande sea $n$).
2. **Como la cota NO es ajustada:** Al dividir $\Theta(n \log n)$ entre $\Theta(n)$, se cancela la $n$, pero **sobrevive el factor $\log_2 n$**. Por eso, cada vez que duplicas $n$ en la tabla (de $100 \to 200 \to 400 \to 800 \to 1\,600 \to 3\,200$), $\log_2 n$ aumenta en $+1$ unidad, y la razón crece de forma constante sumando aproximadamente **+$0.65$** en cada paso ($5.0 \to 5.7 \to 6.2 \to 6.9 \to 7.5 \to 8.2$). Ese crecimiento escalonado es la huella digital exacta de la función $\log n$.