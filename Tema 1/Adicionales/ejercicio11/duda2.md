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

Son (n+1)(W+1) celdas y cada una cuesta O(1) operaciones sobre palabras: **Θ(nW)** operaciones y Θ(nW) memoria (reducible a Θ(W)).


Duda:Por qué dices reducible a Θ(W)??

















La reducción de la memoria de $\mathcal{O}(nW)$ a $\mathcal{O}(W)$ se basa en una propiedad fundamental de la relación de recurrencia de la programación dinámica para la mochila: **para calcular la fila $i$, solo necesitas los datos de la fila inmediatamente anterior ($i-1$).**

No necesitas conservar en memoria las filas $i-2, i-3, \dots, 0$. El historial completo es irrelevante una vez que pasas al siguiente objeto.

---

### ¿Cómo funciona la optimización?

#### 1. Versión de dos filas ($\mathcal{O}(2W) = \mathcal{O}(W)$)

Podrías mantener únicamente dos arreglos de tamaño $W + 1$:

* `prev_row`: Los resultados usando los objetos anteriores.
* `curr_row`: Los resultados calculando con el objeto actual.

Al terminar de procesar el objeto $i$, copias `curr_row` a `prev_row` y repites. Esto reduce drásticamente el uso de memoria RAM, pasando de una matriz gigante de $n \times W$ a solo dos vectores de tamaño $W$.

#### 2. Versión de un solo arreglo ($\mathcal{O}(W)$) — La técnica estándar

Incluso se puede hacer **en un solo arreglo de tamaño $W + 1$** reutilizando el mismo espacio in situ (in-place).

Para lograrlo, la clave es **recorrer la capacidad $c$ de derecha a izquierda** (desde $W$ hasta $w_{i-1}$):

* Si recorrieras de izquierda a derecha, al actualizar una celda con un valor nuevo estarías pisando información de la fila anterior que todavía ibas a necesitar en esa misma iteración.
* Al recorrer de **derecha a izquierda**, cuando vas a calcular la celda $c$, las celdas a la izquierda (menores capacidades) todavía guardan los valores de la fila anterior ($i-1$), por lo que no corres el riesgo de contaminar el cálculo.

---

### Implementación en Python con $\mathcal{O}(W)$ espacio

```python
def mochila_optimizada(w, v, W):
    # Un solo arreglo de tamaño W + 1 inicializado en 0
    dp = [0] * (W + 1)
    
    for weight, val in zip(w, v):
        # Recorremos de W hacia atrás (derecha a izquierda)
        for c in range(W, weight - 1, -1):
            dp[c] = max(dp[c], dp[c - weight] + val)
            
    return dp[W]

```

### ¿Cuál es el costo de esta optimización?

* **Memoria:** Se reduce de $\mathcal{O}(nW)$ a **$\mathcal{O}(W)$** porque el arreglo `dp` solo tiene una dimensión de tamaño $W + 1$.
* **El costo (efecto colateral):** Al destruir las filas anteriores y comprimirlo todo en un solo arreglo unidimensional, **pierdes el rastro de qué objetos exactos elegiste** (la reconstrucción de la solución óptima). Si solo te interesa el *valor máximo* (como pide el algoritmo básico), el espacio $\mathcal{O}(W)$ es perfecto; si además necesitas saber *qué objetos metiste en la mochila*, o guardas una matriz de bits auxiliar de tamaño $\mathcal{O}(nW)$, o aplicas estrategias de backtracking / división y conquista.