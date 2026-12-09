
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

![Gráfica](Figure_1.png) Duda: Realmente esto muestra un crecimiento exponencial?? por que demuestra un crecimiento exponencial?? exponencial en base a qu'e par'ametro??


































¡Sí, absolutamente! Esta gráfica y los datos de la tabla **muestran de forma impecable y clásica un crecimiento exponencial**.

Vamos a responder paso a paso a tus dudas para que veas cómo se conectan los datos con la teoría:

---

### 1. ¿Por qué esto demuestra un crecimiento exponencial? (Análisis de la tabla y la gráfica)

Si miras los datos de la tabla, presta atención a cómo crecen las dos variables principales:

* **El tamaño de la entrada en bits ($b$):** Crece de forma **lineal y suave** (apenas aumenta de $467$ bits a $1011$ bits en todo el recorrido, ¡solo se duplica!).
* **El tiempo de ejecución (segundos):** Pasa de $0.000393$ segundos a $5.613442$ segundos.

#### La prueba matemática en los incrementos:

Mira lo que pasa con el tiempo cada vez que $k$ (los bits de $W$) aumenta en 1 unidad:

* De $k = 16$ a $k = 17$: el tiempo salta de $1.39\text{ s}$ a $2.64\text{ s}$ (se multiplica por $\approx 1.9$).
* De $k = 17$ a $k = 18$: el tiempo salta de $2.64\text{ s}$ a $5.61\text{ s}$ (se vuelve a multiplicar por $\approx 2.1$).

En una gráfica de un algoritmo polinomial, cuando el eje X (bits) crece de manera constante, la curva sube al principio y luego se aplana o crece moderadamente. **Aquí ocurre lo contrario:** la línea empieza horizontal (parece que no pasa nada) y de repente **se dispara verticalmente hacia el cielo** formando una curva cóncava ascendente (forma de "hockey stick" o palo de hockey). Esa curvatura acelerada es la firma visual inconfundible de una función exponencial.

---

### 2. ¿Exponencial en base a qué parámetro?

Esencialmente, el crecimiento es **exponencial en base al tamaño de la entrada en bits ($b$)** (o más específicamente, exponencial respecto a la cantidad de bits de la capacidad, $b_W$).

* **No es exponencial respecto a $n$:** Porque en este experimento el número de objetos se mantuvo **fijo en $n = 40$**. El incremento del tiempo no tiene nada que ver con que haya más objetos.
* **Es exponencial respecto a $W$ (y por tanto a $b_W$):** Como el algoritmo ejecuta $n \cdot W$ operaciones, y construimos el experimento haciendo que $W = 2^k$, el tiempo de ejecución duplicaba su valor físico exacto cada vez que sumabas **un solo bit** a $k$.

Por lo tanto, la función de costo se comporta como:


$$\text{Tiempo} \propto n \cdot 2^{b_W}$$

Como el tamaño total de la entrada en bits $b$ incluye a $b_W$, la complejidad temporal del algoritmo con respecto al tamaño de la entrada es $\mathcal{O}(2^b)$. ¡De ahí viene lo de *exponencial en el tamaño de la entrada*!