# Ejercicio 11 — La mochila entera por programación dinámica: ¿es polinomial?

★★ · Conferencia 1.

## Enunciado

La mochila entera se resuelve con programación dinámica en **O(nW)**, donde W es la capacidad. Mide el tamaño de la entrada en bits, como en la sección 8 de la conferencia 1. ¿Es polinomial ese algoritmo? ¿En qué se parece a la primalidad por división?


*Interpretación.* El PDF deja en blanco la cota; la leo como **O(nW)**, que es la tabla de n+1 por W+1 que se ve en Estructuras de Datos. 

## Preguntas que deberías poder responder

**P1.** ¿Qué es el tamaño de la entrada de este problema?

**R1.** El número de bits que ocupa escribirla: b = Σᵢ (bits de wᵢ) + Σᵢ (bits de vᵢ) + bits de W + O(n). El dato clave es que W aporta ⌊log₂ W⌋ + 1 bits, no W bits.

**P2.** ¿Cuál es la definición de polinomial que hay que usar?

**R2.** Que el costo sea O(bᵏ) para algún k fijo, con b el tamaño **en bits**. No "polinomial en n" ni "polinomial en el valor de los números".

**P3.** Escribiendo W en función de sus bits, ¿qué forma tiene la cota?

**R3.** Si W tiene b_W bits, entonces W puede valer hasta 2^{b_W} − 1, luego O(nW) = O(n·2^{b_W}) = O(n·2^b): exponencial en el tamaño de la entrada.

**P4.** ¿Cuándo sí es polinomial?

**R4.** Cuando W está acotado por un polinomio en n, es decir cuando los números son "pequeños" en relación con la cantidad de objetos. Entonces b_W = O(log n) y nW = O(n^{k+1}). Eso es lo que se llama **pseudopolinomial**: polinomial en el valor, exponencial en la longitud.
Duda: cuando puede suceder este caso y por que puede suceder?? ponme un ejemplo? visual de entrada sencillo que me permita entender cuando sucede esto, y en ese ejemplo como sucede?
**P5.** ¿En qué se parece a la primalidad por división?

**R5.** En la misma ilusión óptica. Probar divisores hasta √N es un solo ciclo de √N vueltas, y √N = 2^{b/2} con b los bits de N: un ciclo cuyo número de vueltas es el **valor** de un número de la entrada es exponencial en su longitud.

**P6.** ¿Se puede concluir que la mochila es intratable?

**R6.** No. Lo demostrado es que **este** algoritmo no es polinomial, no que no exista ninguno. La diferencia con la primalidad es que allí sí apareció uno (AKS, 2002), mientras que para la mochila encontrarlo demostraría P = NP, porque es NP-difícil.

## Cómo encajan

Todo el ejercicio es aplicar la definición de la sección 8 con cuidado: el costo se compara con los **bits**, y W aparece en la entrada escrito en binario, así que su longitud es logarítmica en su valor. Sustituyendo W = Θ(2^{b_W}) en nW queda una exponencial, y el algoritmo cae del lado malo (P3). P4 explica por qué nadie lo llama exponencial en la práctica, y P5 identifica el patrón: un ciclo cuyo número de vueltas es el valor de un número de la entrada. P6 impide la conclusión fácil, que es el error contrario.

## Solución
El problema de la mochila consiste en dado n objetos con pesos enteros w₁, …, wₙ y valores v₁, …, vₙ, una capacidad entera W, se pide el valor máximo de un subconjunto con peso total ≤ W. 

DUDA: Me queda duda aquí quién es v1, ..., vn si w1, ..., wn son los pesos de cada uno de los n objetos?? si es posible dame un ejemplo sencillo donde poder ver qué cosas son los valores de cada cosa?


Modelo: word RAM; cada celda de la tabla se calcula con O(1) operaciones sobre palabras. 
Para este problema el algoritmo que lo resuelve es el que realiza la tabla con T[i][c] = valor máximo usando los primeros i objetos con capacidad c:

```python
def mochila(w, v, W):
    n = len(w)
    T = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for c in range(W + 1):
            T[i][c] = T[i-1][c]
            if w[i-1] <= c:
                T[i][c] = max(T[i][c], T[i-1][c - w[i-1]] + v[i-1])
    return T[n][W]
```

Son (n+1)(W+1) celdas y cada una cuesta O(1) operaciones sobre palabras: **Θ(nW)** operaciones y Θ(nW) memoria.


**El tamaño de la entrada, en bits.** Escribir la entrada cuesta:

$$
b = \sum_i (\lfloor \log_2 w_i \rfloor + 1)
+ \sum_i (\lfloor \log_2 v_i \rfloor + 1)
+ (\lfloor \log_2 W \rfloor + 1)
+ O(n)
$$

Agregar: Aqgregar aqu'i debajo de cada sumatoria qu'e es lo que se suma en cada caso y como se llega a esta sumatoria

**DUDA:** ¿Por qué escribir la entrada aquí cuesta esto? ¿Y por qué hay que escribirlo?

Llamemos:

$$
b_W = \lfloor \log_2 W \rfloor + 1
$$

al número de bits de la capacidad. 

$$
b_V = \lfloor \log_2 max(v_i) \rfloor + 1
$$ Es el número de bits necesarios para escribir el valor máximo de los objetos ($v_i$).


Como $w_i \leq W$ puede suponerse sin pérdida (un objeto más pesado que la mochila se descarta), el término de los pesos es a lo sumo $n \cdot b_W$, y:

$$
b = O(n \cdot b_W + n \cdot b_V)
$$

y

$$
b \geq b_W
$$

Con $b_V$ los bits del mayor valor. Lo importante es la desigualdad de la derecha:

$$
b_W \leq b
$$

Como $b_W$ es la cantidad de bits necesarios para escribir $W$, el valor numérico máximo que puedes almacenar con $b_W$ bits está acotado por $2^{b_W}$. 

| Capacidad en decimal ($W$) | Representación en Binario | Bits necesarios ($b_W = \lfloor \log_2 W \rfloor + 1$) | Relación con $2^{b_W}$ |
| --- | --- | --- | --- |
| **$1$** | `1` | $1$ bit | $1 \approx 2^0$ |
| **$2$** | `10` | $2$ bits | $2 = 2^1$ |
| **$4$** | `100` | $3$ bits | $4 = 2^2$ |
| **$8$** | `1000` | $4$ bits | $8 = 2^3$ |
| **$1,000,000$** | `11110100001001000000` | $20$ bits | $10^6 \approx 2^{20}$ |


Por lo tanto, el valor de $W$ crece exponencialmente respecto a su cantidad de bits:


$$W = \Theta(2^{b_W})$$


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


Con números concretos, n = 100 objetos con pesos y valores de la misma longitud que W:

| bits de W | W | b (bits de la entrada) | n·W (operaciones) | b³ |
|---|---|---|---|---|
| 10 | 1 024 | 2 010 | 1.02 × 10⁵ | 8.1 × 10⁹ |
| 20 | 1 048 576 | 4 020 | 1.05 × 10⁸ | 6.5 × 10¹⁰ |
| 30 | 1.07 × 10⁹ | 6 030 | 1.07 × 10¹¹ | 2.2 × 10¹¹ |
| 40 | 1.10 × 10¹² | 8 040 | 1.10 × 10¹⁴ | 5.2 × 10¹¹ |
| 60 | 1.15 × 10¹⁸ | 12 060 | 1.15 × 10²⁰ | 1.8 × 10¹² |

La entrada crece linealmente (de 2 010 a 12 060 bits, factor 6) y el trabajo crece como 10¹⁵. A partir de los 30 bits de capacidad, nW ya supera b³, y la distancia se dispara. Y con 60 bits la entrada son mil quinientos bytes, que cabe en un mensaje de texto, mientras el algoritmo pide 10²⁰ operaciones.
Duda: por qu'e en la tabla no se tiene en cuenta los valores de v1, ... , vn?? si puedes ponme un ejemplo visual de valorreal que puede coger la tabla, un numero de 10 bits de W, quien seria W, cu'antos ser'ian sus bits de entrada y como se calcularian??
cuantas sus n*w operaciones y como se calcularian. si quieres en vez de 10 bits hazme el análisis con un número más pequeño para entenderlo mejor\dots

Duda: Explícame con más detalles la tabla anterior, qué quieres decir en ella y a partir de qué la creaste?? y por qué sabes que se comporta así

**Cuándo sí sirve.** Si W = O(n^k), entonces b_W = O(log n), nW = O(n^{k+1}) y el algoritmo **sí** es polinomial en el tamaño de la entrada. Por eso la programación dinámica de la mochila es perfectamente útil en la práctica: las instancias reales suelen tener capacidades modestas. Lo que no se puede hacer es llamarla "algoritmo polinomial para la mochila" sin la letra chica.

Duda: Explícame con más detalles por qué sucede esto
Si W = O(n^k), entonces b_W = O(log n), nW = O(n^{k+1}) y el algoritmo **sí** es polinomial en el tamaño de la entrada.?? Cuándo es que esto puede suceder??




















## Para complementar después

- Medir el tiempo real de la tabla para n fijo y W creciendo en potencias de 2, y graficarlo contra el número de bits de la entrada, que es donde la curva exponencial se ve en lugar de deducirse.







Aquí tienes el script en Python diseñado para realizar este análisis empírico. El código fija el número de objetos $n$, hace crecer la capacidad $W$ en potencias de 2, calcula con precisión el tamaño total de la entrada en bits ($b$), mide el tiempo real de ejecución y genera una gráfica donde se aprecia claramente la curva exponencial.

### Script de Python para el Benchmark

```python
import time
import random
import matplotlib.pyplot as plt

def mochila_dp(w, v, W):
    """Implementación clásica de la mochila por programación dinámica."""
    n = len(w)
    T = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for c in range(W + 1):
            T[i][c] = T[i-1][c]
            if w[i-1] <= c:
                T[i][c] = max(T[i][c], T[i-1][c - w[i-1]] + v[i-1])
    return T[n][W]

def ejecutar_benchmark():
    n = 40  # Número fijo de objetos
    # Probamos con W = 2^k para k de 4 a 18 (evitando desbordamientos excesivos de memoria en Python)
    k_values = range(4, 19)
    
    bits_list = []
    times_list = []
    
    print(f"Iniciando benchmark con n = {n} objetos...\n")
    print(f"{'k (bits W)':<12} | {'W':<12} | {'Bits de entrada (b)':<20} | {'Tiempo (s)':<12}")
    print("-" * 62)
    
    for k in k_values:
        W = 2**k
        
        # Generamos pesos y valores aleatorios acotados por W
        random.seed(42)  # Garantiza reproducibilidad
        w = [random.randint(1, max(1, W // 2)) for _ in range(n)]
        v = [random.randint(1, 1000) for _ in range(n)]
        
        # Cálculo exacto del tamaño de la entrada en bits (b)
        b_W = W.bit_length()
        b_w_total = sum(wi.bit_length() for wi in w)
        b_v_total = sum(vi.bit_length() for vi in v)
        b_total = b_W + b_w_total + b_v_total
        
        # Medición del tiempo real de ejecución
        inicio = time.perf_counter()
        mochila_dp(w, v, W)
        fin = time.perf_counter()
        
        tiempo_transcurrido = fin - inicio
        
        bits_list.append(b_total)
        times_list.append(tiempo_transcurrido)
        
        print(f"{k:<12} | {W:<12} | {b_total:<20} | {tiempo_transcurrido:<12.6f}")
        
        # Detener si el tiempo supera los 4 segundos para evitar congelar la terminal
        if tiempo_transcurrido > 4.0:
            print("\n[Aviso] Se detiene la ejecución anticipadamente porque el tiempo superó el umbral seguro.")
            break

    # Generación de la gráfica
    plt.figure(figsize=(10, 6))
    plt.plot(bits_list, times_list , marker='o', linestyle='-', color='crimson', linewidth=2, label='Tiempo empírico $\Theta(nW)$')
    plt.title('Crecimiento Exponencial del Algoritmo de la Mochila (Pseudopolinomial)', fontsize=13, fontweight='bold')
    plt.xlabel('Tamaño de la entrada en bits ($b$)', fontsize=11)
    plt.ylabel('Tiempo de ejecución (segundos)', fontsize=11)
    plt.grid(True, which="both", ls="--", alpha=0.7)
    plt.legend(fontsize=11)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    ejecutar_benchmark()

```

---

### Descripción del código para tu reporte

> El script implementa un banco de pruebas empírico que fija el número de objetos en $n = 40$ y duplica iterativamente la capacidad de la mochila haciendo $W = 2^k$ (con $k$ desde 4 hasta 18). En cada iteración:
> 1. **Calcula el tamaño real de la entrada en bits ($b$):** Suma los bits necesarios para representar binariamente la capacidad $W$ (`bit_length()`), más los bits de todos los pesos y valores generados.
> 2. **Mide el rendimiento:** Ejecuta el algoritmo clásico de programación dinámica utilizando `time.perf_counter()` para capturar con alta precisión el tiempo de CPU transcurrido.
> 3. **Grafica los resultados:** Traza una gráfica de dispersión y líneas relacionando el **tamaño de la entrada en bits** en el eje $X$ frente al **tiempo de ejecución** en el eje $Y$.
> 
> 
> El gráfico resultante evidencia visualmente que, a pesar de que el tamaño de la entrada en bits $b$ crece de manera lineal (o moderadamente a lo largo del eje horizontal), el tiempo de ejecución experimenta un **crecimiento exponencial** inconfundible, corroborando de manera práctica por qué el algoritmo se clasifica estrictamente como *pseudopolinomial* y no polinomial.





Aquí tienes la sección lista para incorporar a tu archivo `.md`, integrando los resultados de la ejecución empírica, la gráfica generada y un análisis técnico detallado de ambos elementos.

---

## Resultados Empíricos y Validación Experimental

A continuación, se presentan los resultados obtenidos al ejecutar el script de benchmark con un número fijo de objetos $n = 40$ y haciendo crecer exponencialmente la capacidad de la mochila ($W = 2^k$):

```text
ciclo11$ python3 benchmark.py
Iniciando benchmark con n = 40 objetos...

k (bits W)   | W            | Bits de entrada (b)  | Tiempo (s)  
--------------------------------------------------------------
4            | 16           | 467                  | 0.000393    
5            | 32           | 495                  | 0.000718    
6            | 64           | 527                  | 0.001291    
7            | 128          | 566                  | 0.002467    
8            | 256          | 604                  | 0.008249    
9            | 512          | 645                  | 0.016141    
10           | 1024         | 684                  | 0.036805    
11           | 2048         | 725                  | 0.068323    
12           | 4096         | 766                  | 0.115172    
13           | 8192         | 806                  | 0.221518    
14           | 16384        | 847                  | 0.451542    
15           | 32768        | 888                  | 0.885742    
16           | 65536        | 929                  | 1.392581    
17           | 131072       | 970                  | 2.641650    
18           | 262144       | 1011                 | 5.613442    

[Aviso] Se detiene la ejecución anticipadamente porque el tiempo superó el umbral seguro.

```

---

## Visualización del Rendimiento

La siguiente gráfica relaciona el **tamaño total de la entrada en bits ($b$)** frente al **tiempo de ejecución en segundos**:

![Gráfica](Figure_1.png)


Duda: Realmente esto muestra un crecimiento exponencial?? por que demuestra un crecimiento exponencial?? exponencial en base a qu'e par'ametro??

---

## Análisis Técnico de los Resultados

La combinación de la tabla de datos y la gráfica empírica permite observar con total claridad el comportamiento teórico del algoritmo de la mochila mediante programación dinámica:

1. **Crecimiento Lineal del Tamaño de Entrada ($b$):**
Mientras $k$ (los bits de $W$) duplica su valor en cada paso, el tamaño total de la entrada en bits $b$ crece de manera completamente **lineal** (pasando de 467 bits a 1,011 bits; es decir, un factor de multiplicación inferior a 2.2). En un algoritmo verdaderamente polinomial, duplicar o multiplicar por poco más de dos el tamaño de la entrada solo incrementaría el tiempo de ejecución de forma moderada o polinómica ($O(b^k)$).

Duda: Por qu'e mientras Mientras $k$ (los bits de $W$) duplica su valor en cada paso, el tamaño total de la entrada en bits $b$ crece de manera completamente **lineal** (pasando de 467 bits a 1,011 bits; es decir, un factor de multiplicación inferior a 2.2).?? por qu'e dices que la cantidad crece de manera completamente lineal?? y por que esa cantidad crece lineal mientras k duplica su valor en cada paso??


2. **Explosión Exponencial del Tiempo:**
En stark contraste con el crecimiento de $b$, el tiempo de ejecución escala de forma drástica. Comienza siendo imperceptible ($0.00039$ segundos para $k=4$) y se dispara hasta superar los $5.6$ segundos en $k=18$. Visualmente, la curva de la gráfica exhibe la clásica **inflexión exponencial** (forma de "palo de hockey"): permanece casi plana al inicio y se eleva verticalmente conforme avanza el eje horizontal.
3. **Confirmación de la Naturaleza Pseudopolinomial:**
Este comportamiento empírico valida de forma irrefutable que el algoritmo es **pseudopolinomial**. Aunque la complejidad temporal $\Theta(n \cdot W)$ parezca lineal respecto al valor numérico bruto de $W$, al evaluarla en función del **tamaño real de la entrada en bits** ($b = \Theta(n \cdot b_W)$), la dependencia real es $\Theta(n \cdot 2^{b_W})$, lo que se traduce en una curva exponencial ineludible que vuelve inviable el cómputo para valores de capacidad medianamente grandes.