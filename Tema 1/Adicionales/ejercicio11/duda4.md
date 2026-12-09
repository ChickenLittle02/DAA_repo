
**¿Es polinomial?** No. Sustituyendo:

$$
\Theta(nW) = \Theta(n \cdot 2^{b_W})
$$

Duda: Por qu'e puedes sutituir esto así?? y para qué lo haces??


Para ver que no es $O(b^k)$, basta fijar $n$ y hacer crecer $W$. Con $n = 1$ y una capacidad de $b_W$ bits, la entrada tiene $b = \Theta(b_W)$ bits y el algoritmo da:

$$
\Theta(2^{b_W}) = \Theta(2^b)
$$

pasos. No existe $k$ con:

Duda: por qu'e Con $n = 1$ y una capacidad de $b_W$ bits, la entrada tiene $b = \Theta(b_W)$ bits y el algoritmo da: $$
\Theta(2^{b_W}) = \Theta(2^b)
$$ pasos?? expl'icame esto con más detalles

$$
2^b = O(b^k)
$$

El algoritmo es **pseudopolinomial**: polinomial en el valor de $W$, exponencial en su longitud binaria.

Duda: Por qué es polinomial en el valor de W y exponencial en su longitud binaria?? donde lo demuestras??



**Duda:** ¿Por qué es polinomial en el valor de $W$ y exponencial en su longitud binaria?














Vamos a desglosar estas tres dudas fundamentales con todo el rigor teórico de complejidad computacional que necesitas como estudiante de Ciencias de la Computación.

---

### 1. ¿Por qué puedes sustituir $W = \Theta(2^{b_W})$ y para qué lo haces?

#### ¿Por qué es válida la sustitución?

Por definición, el número de bits necesarios para representar un entero positivo $W$ en binario es:


$$b_W = \lfloor \log_2 W \rfloor + 1$$


Esto implica directamente que el valor numérico de $W$ está acotado por las potencias de 2 correspondientes a sus bits:


$$2^{b_W - 1} \le W < 2^{b_W}$$


Escrito en notación asintótica, esto significa exactamente que **$W = \Theta(2^{b_W})$**. El valor de $W$ crece exponencialmente respecto a la cantidad de bits que se usan para escribirlo.

#### ¿Para qué se hace?

Se hace porque **en teoría de la complejidad, el tamaño de la entrada de un problema se mide estrictamente en bits ($b$), no en el valor numérico de los números**.

* Un algoritmo se considera **polinomial** si su tiempo de ejecución es $O(b^k)$ (donde $b$ es la longitud de la entrada en bits).
* Si dejas la cota como $O(nW)$, estás evaluando el costo en función del *valor* de $W$. Para saber si el algoritmo es verdaderamente polinomial según la teoría de complejidad, estás obligado lógicamente a expresar ese costo en función de la **longitud de la representación** ($b_W$ o $b$). Al hacer la sustitución, revelas el verdadero comportamiento del algoritmo frente al tamaño real del archivo de entrada.

---

### 2. Explicación detallada: Con $n = 1$, ¿por qué la entrada tiene $b = \Theta(b_W)$ bits y el algoritmo da $\Theta(2^b)$ pasos?

Analicemos qué pasa si fijamos $n = 1$ (un solo objeto, con un peso $w_1$ y un valor $v_1$) y una capacidad de la mochila $W$ que ocupa $b_W$ bits:

1. **El tamaño de la entrada en bits ($b$):**
El tamaño total de la entrada es la suma de los bits de todos sus componentes:

$$b = \text{bits}(n) + \text{bits}(w_1) + \text{bits}(v_1) + \text{bits}(W)$$


* Como $n = 1$, su representación en binario ocupa un número constante de bits ($\text{bits}(1) = 1$).
* Como $w_1 \le W$, los bits de $w_1$ no pueden superar a los bits de $W$ (es decir, $\text{bits}(w_1) \le b_W$). Lo mismo aplica para $v_1$ en un escenario estándar de acotación.
* Por lo tanto, el término dominante en la longitud total de la entrada $b$ es precisamente **$b_W$**. Concluimos que **$b = \Theta(b_W)$**.


2. **Los pasos del algoritmo:**
La cota temporal original del algoritmo de programación dinámica es $\Theta(n \cdot W)$.
* Sustituyendo $n = 1$: el costo es $\Theta(1 \cdot W) = \Theta(W)$.
* Sabiendo que $W = \Theta(2^{b_W})$: el costo se vuelve $\Theta(2^{b_W})$.
* Como acabamos de demostrar que $b = \Theta(b_W)$, sustituimos $b_W$ por $b$ y obtenemos:

$$\Theta(2^{b_W}) = \Theta(2^b)$$





Esto demuestra formalmente que, para un tamaño de entrada de $b$ bits, el algoritmo realiza $\Theta(2^b)$ operaciones. Como $2^b$ crece mucho más rápido que cualquier polinomio $O(b^k)$, **el algoritmo no es polinomial**.

---

### 3. ¿Por qué es polinomial en el valor de $W$ y exponencial en su longitud binaria? ¿Dónde se demuestra?

Esta es la distinción conceptual clave que separa a los algoritmos **pseudopolinomiales** de los verdaderamente polinomiales:

* **Es polinomial en el *valor* de $W$:**
Si miras la expresión $\Theta(n \cdot W)$, el tiempo de ejecución es lineal respecto al número $W$ (un polinomio de grado 1, $W^1$). Si el valor numérico de $W$ es pequeño (por ejemplo, $W = 100$), el algoritmo hace pocos cálculos. Esto asume el modelo de *Word RAM* donde operar con el número $W$ toma tiempo constante $O(1)$, ignorando cuántos bits ocupa.
* **Es exponencial en la *longitud binaria* ($b_W$):**
En cuanto mides la entrada de forma rigurosa (cuántos ceros y unos tienes que escribir en el archivo de texto para representar $W$), descubres que $W = 2^{b_W}$. Al reescribir la complejidad, el término $W$ se convierte en $2^{b_W}$, transformando la función de lineal ($W$) a **exponencial en el tamaño del bit** ($2^{b_W}$).

#### ¿Dónde se demuestra?

Esta demostración se construye exactamente en los dos bloques matemáticos que acabamos de recorrer:

1. Partiendo de la cota de la tabla de programación dinámica: $\text{Tiempo} = \Theta(n \cdot W)$.
2. Aplicando la definición de longitud en bits de un número: $W = \Theta(2^{b_W})$.
3. Sustituyendo para obtener $\Theta(n \cdot 2^{b_W})$.
4. Concluyendo que, dado que el tamaño de la entrada en bits es $b \ge b_W$, el peor caso del algoritmo escala como $2^b$, lo cual **viola la definición de tiempo polinomial** ($O(b^k)$).

Por esta razón exacta, un algoritmo cuya complejidad depende del *valor numérico* de los datos de entrada (y no de su longitud en bits) recibe el nombre técnico de **pseudopolinomial**.