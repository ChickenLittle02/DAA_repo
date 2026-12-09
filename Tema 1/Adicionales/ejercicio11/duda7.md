## Análisis Técnico de los Resultados

La combinación de la tabla de datos y la gráfica empírica permite observar con total claridad el comportamiento teórico del algoritmo de la mochila mediante programación dinámica:

1. **Crecimiento Lineal del Tamaño de Entrada ($b$):**
Mientras $k$ (los bits de $W$) duplica su valor en cada paso, el tamaño total de la entrada en bits $b$ crece de manera completamente **lineal** (pasando de 467 bits a 1,011 bits; es decir, un factor de multiplicación inferior a 2.2). En un algoritmo verdaderamente polinomial, duplicar o multiplicar por poco más de dos el tamaño de la entrada solo incrementaría el tiempo de ejecución de forma moderada o polinómica ($O(b^k)$).

Duda: Por qu'e mientras Mientras $k$ (los bits de $W$) duplica su valor en cada paso, el tamaño total de la entrada en bits $b$ crece de manera completamente **lineal** (pasando de 467 bits a 1,011 bits; es decir, un factor de multiplicación inferior a 2.2).?? por qu'e dices que la cantidad crece de manera completamente lineal?? y por que esa cantidad crece lineal mientras k duplica su valor en cada paso??
























Hay una confusión muy común con las palabras que vale la pena aclarar de inmediato, y al hacerlo vas a entender perfectamente por qué ocurre ese fenómeno en la tabla.

Vamos a separar los dos conceptos que se están cruzando: **lo que hace $k$** y **cómo crece $b$**.

---

### 1. Corrección clave: $k$ no se duplica, $k$ aumenta de 1 en 1 (linealmente)

En el script de Python, `k_values = range(4, 19)` significa que **$k$ toma los valores: 4, 5, 6, 7, 8, ..., 18**.

* **$k$ aumenta de manera estrictamente lineal** (suma exactamente `+1` en cada paso).
* Como $W = 2^k$, **lo que se duplica en cada paso es el valor numérico de $W$** (cuando $k=4$, $W=16$; cuando $k=5$, $W=32$; cuando $k=6$, $W=64$, y así sucesivamente).

---

### 2. ¿Por qué el tamaño total de la entrada en bits ($b$) crece de manera completamente lineal?

Como $k$ aumenta sumando un valor constante por paso (+1), el número de bits necesarios para escribir la capacidad ($b_W$) también aumenta de forma constante en cada iteración (aproximadamente 1 bit más por cada incremento de $k$).

Si miras la columna de bits de entrada ($b$) en tu tabla:

* $467 \rightarrow 495 \rightarrow 527 \rightarrow 566 \rightarrow 604$...
* Los incrementos de bits de una fila a la siguiente son pequeños y estables (añade unas pocas decenas de bits por paso).

**¿Por qué se llama crecimiento lineal?**
Porque el tamaño en bits $b$ crece de forma **aditiva** (sumando una cantidad proporcional constante de bits por cada paso de $k$), **no de forma multiplicativa o exponencial**. Si graficas $k$ en el eje X y los bits $b$ en el eje Y, obtienes una línea recta perfecta.

---

### 3. El contraste definitivo (La razón del gráfico de hockey)

Aquí es donde radica la magia y la trampa del algoritmo de la mochila:

1. **En el eje X (Bits de entrada, $b$):** Avanzas de forma **lineal** (sumando pasito a pasito unos pocos bits en cada iteración, pasando de 467 a 1,011 bits en total; un factor inferior a 2.2).
2. **En el eje Y (Tiempo / Operaciones, $n \cdot W$):** Como $W = 2^k$, cada vez que das un pasito lineal en $k$ (aumentando un solo bit), **el valor de $W$ se multiplica por 2**. Por lo tanto, el tiempo de ejecución **se duplica** en cada iteración.

Duplicar el tiempo de ejecución de manera constante por cada bit que añades es la definición exacta de un **crecimiento exponencial**.

Es por eso que en la gráfica ves que, aunque la entrada en bits apenas se estiró un poco horizontalmente (crecimiento lineal de 467 a 1,011), el tiempo vertical se disparó de forma vertical hasta los 5.6 segundos. ¡La entrada creció de forma lineal, pero el trabajo necesario explotó de forma exponencial!