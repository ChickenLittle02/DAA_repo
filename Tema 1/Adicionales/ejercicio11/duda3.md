
Llamemos:

$$
b_W = \lfloor \log_2 W \rfloor + 1
$$

al número de bits de la capacidad. Como $w_i \leq W$ puede suponerse sin pérdida (un objeto más pesado que la mochila se descarta), el término de los pesos es a lo sumo $n \cdot b_W$, y:

$$
b = O(n \cdot b_W + n \cdot b_V)
$$

y

$$
b \geq b_W
$$

**Duda:** ¿Quiénes son $b_W$ y $b_V$? ¿Por qué $b_W = \lfloor \log_2 W \rfloor + 1$?

Con $b_V$ los bits del mayor valor. Lo importante es la desigualdad de la derecha:

$$
b_W \leq b
$$

Duda: Por qu'e es importante esta desigualdad?? qué defne??


y

$$
W = \Theta(2^{b_W})
$$

duda: por qu'e saltas de la desigualdad a esta relaci'on, como llegas a ella??
Agregar aqu'i una imagen con un ejemplo de un W y por que es \Theta(2^{b_W})??















Desglosemos punto por punto cada una de estas dudas con el rigor matemático y la intuición visual que necesitas.

---

### 1. ¿Quiénes son $b_W$ y $b_V$? ¿Por qué $b_W = \lfloor \log_2 W \rfloor + 1$?

* **$b_W$:** Es el **número de bits** necesarios para escribir la capacidad de la mochila ($W$) en notación binaria (ceros y unos).
* **$b_V$:** Es el número de bits necesarios para escribir el valor máximo de los objetos ($v_i$).

#### ¿De dónde sale la fórmula $\lfloor \log_2 W \rfloor + 1$?

Cualquier número entero positivo $W$ se puede representar en binario utilizando un número específico de bits. El logaritmo en base 2 mide cuántas potencias de 2 caben en $W$:

* Si $W = 5$, $\log_2(5) \approx 2.32$. Si tomamos la parte entera ($\lfloor 2.32 \rfloor = 2$) y le sumamos $1$, obtenemos **$3$ bits**.
* Comprobación: En binario, el número $5$ se escribe como `101`, que efectivamente ocupa **3 dígitos (bits)** ($4 + 0 + 1 = 5$).

---

### 2. ¿Por qué es importante la desigualdad $b_W \leq b$? ¿Qué define?

* **¿Qué es $b$?** Es el **tamaño total de la entrada en bits** (es decir, cuántos ceros y unos ocupa todo el archivo de entrada: la lista de pesos, la lista de valores y la capacidad $W$ juntos).
* **¿Por qué se cumple $b_W \leq b$?** Como el tamaño total $b$ se calcula sumando varios términos positivos (incluyendo $n \cdot b_W$), cualquier parte individual de esa entrada (en este caso, los bits de la capacidad $W$) no puede superar al total. Es una simple cota de partes a un todo.
* **Lo que define:** Conecta directamente el tamaño de la capacidad expresada en bits con el tamaño total del problema. Establece que **los bits de $W$ están acotados por el tamaño de la entrada**.

---

### 3. ¿Por qué saltas de la desigualdad a la relación $W = \Theta(2^{b_W})$?

Aquí está la clave del engaño del algoritmo.

Como $b_W$ es la cantidad de bits necesarios para escribir $W$, el valor numérico máximo que puedes almacenar con $b_W$ bits está acotado por $2^{b_W}$. Por lo tanto, el valor de $W$ crece exponencialmente respecto a su cantidad de bits:


$$W = \Theta(2^{b_W})$$

#### Ejemplo visual y numérico de por qué $W = \Theta(2^{b_W})$

Observa la siguiente tabla de conversión entre el valor decimal de $W$ y su representación en bits ($b_W$):

| Capacidad en decimal ($W$) | Representación en Binario | Bits necesarios ($b_W = \lfloor \log_2 W \rfloor + 1$) | Relación con $2^{b_W}$ |
| --- | --- | --- | --- |
| **$1$** | `1` | $1$ bit | $1 \approx 2^0$ |
| **$2$** | `10` | $2$ bits | $2 = 2^1$ |
| **$4$** | `100` | $3$ bits | $4 = 2^2$ |
| **$8$** | `1000` | $4$ bits | $8 = 2^3$ |
| **$1,000,000$** | `11110100001001000000` | $20$ bits | $10^6 \approx 2^{20}$ |

* **La conclusión clave:** Si la complejidad temporal del algoritmo de programación dinámica es **$O(n \cdot W)$**, y sustituimos $W$ por su equivalente en función de los bits ($W = \Theta(2^{b_W})$) y sabemos que $b_W \le b$, la complejidad real en función del tamaño de la entrada en bits es:

$$\mathcal{O}(n \cdot 2^{b_W}) \implies \mathcal{O}(n \cdot 2^b)$$


* Al depender de $2^b$ (exponencial en el tamaño de los bits de entrada), el algoritmo deja de ser polinomial y se clasifica formalmente como **exponencial** (o pseudopolinomial).