## 2. Descripción del Algoritmo (Pila Monótona Estricta)

Para evitar el cálculo ingenuo de costo $\mathcal{O}(n^2)$ o $\mathcal{O}(n^3)$, implementamos una estrategia basada en una **pila monótona de índices**. Para cada barra $i$, determinamos de forma implícita sus límites de extensión máxima a la izquierda ($L_i$) y a la derecha ($R_i$), es decir, las barras adyacentes estrictamente menores que $h_i$.


duda: por qué dices aqui para evitar el cálculo ingenuo de costo $\mathcal{O}(n^2)$ o $\mathcal{O}(n^3)$,??

### Pseudocódigo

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

Duda: Explícame con detalles cómo funciona cada línea de este código, qué hace este algoritmo??





¡Excelente pregunta para el examen final! Vamos a desglosar ambas dudas paso a paso, con el rigor técnico que exige un curso de Diseño y Análisis de Algoritmos (DAA).

---

## 1. ¿Por qué se habla de un cálculo ingenuo de costo $\mathcal{O}(n^2)$ o $\mathcal{O}(n^3)$?

El costo "ingenuo" o de fuerza bruta se refiere a intentar evaluar todas las combinaciones posibles de rectángulos para encontrar el de mayor área:

1. **Costo $\mathcal{O}(n^3)$ (Fuerza Bruta Pura):**
* Hay $\frac{n(n+1)}{2} = \mathcal{O}(n^2)$ pares posibles de índices $(l, r)$ que definen un rectángulo válido.
* Para cada par $(l, r)$, si calculamos la altura mínima $\min_{l \le k \le r} \{h_k\}$ recorriendo elemento por elemento desde $l$ hasta $r$, nos toma $\mathcal{O}(n)$ en el peor de los casos.
* Multiplicando ambas complejidades, el total es $\mathcal{O}(n^2 \cdot n) = \mathcal{O}(n^3)$.


2. **Costo $\mathcal{O}(n^2)$ (Fuerza Bruta Optimizada):**
* Si fijamos el inicio $l$ y vamos expandiendo $r$ de forma acumulativa, podemos mantener el valor mínimo sobre la marcha en tiempo $\mathcal{O}(1)$.
* Esto reduce el costo a $\mathcal{O}(n^2)$ al evaluar todos los pares de subarreglos.



El objetivo de la **pila monótona** es romper esta barrera cuadrática o cúbica y resolver el problema en **tiempo lineal $\mathcal{O}(n)$**, ya que cada índice entra y sale de la pila a lo sumo una vez.

---

## 2. ¿Qué hace este algoritmo? (Visión Global)

El algoritmo de la **pila monótona estricta** calcula el área máxima de un rectángulo en un histograma aprovechando una propiedad clave: **para cada barra individual $h_i$, podemos asumir que es la altura limitante (la más baja) del rectángulo y calcular qué tan lejos puede extenderse hacia la izquierda y hacia la derecha** antes de encontrar una barra más baja.

La pila almacena **índices** de forma que las alturas correspondientes en el arreglo $H$ estén en **orden estrictamente creciente**. Cuando encontramos una barra más baja que la que está en la cima de la pila, sabemos que hemos encontrado el límite derecho de esa barra almacenada, lo que nos permite calcular su área máxima de inmediato.

---

## 3. Explicación detallada línea por línea del código

Analicemos qué hace exactamente cada instrucción del pseudocódigo:

* **`def area_maxima_histograma(H: list[int]) -> int:`**
* Define la función principal que recibe el arreglo de alturas $H$ y retorna un entero con el área máxima encontrada.


* **`n = len(H)`**
* Almacena el número total de barras del histograma en la variable $n$.


* **`stack = []`**
* Inicializa una lista vacía que funcionará como una **pila (stack)** de tipo LIFO (Last-In, First-Out). En ella **solo guardaremos índices** de las barras, no sus alturas directamente.


* **`max_area = 0`**
* Variable acumuladora que rastrea el área máxima encontrada hasta el momento. Comienza en $0$.


* **`for i in range(n + 1):`**
* Recorre los índices desde $0$ hasta $n$ (inclusive). Nota que el bucle llega hasta $n$, lo cual es un truco elegante: el índice $n$ actúa como un **elemento centinela** al final para forzar el vaciado de la pila.


* **`current_height = 0 if i == n else H[i]`**
* Define la altura actual a procesar. Si estamos en el ciclo especial $i = n$ (el centinela), asigna una altura de $0$; de lo contrario, toma la altura real de la barra $H[i]$. Una altura de $0$ es útil porque es menor que cualquier altura positiva, forzando a vaciar la pila al final.


* **`while stack and H[stack[-1]] > current_height:`**
* Mientras la pila no esté vacía (`stack`) y la altura de la barra ubicada en la cima de la pila (`H[stack[-1]]`) sea **mayor** que la altura actual (`current_height`), significa que la barra en la cima ya no puede seguir extendiéndose hacia la derecha (encontramos una barra más baja que la corta).


* **`top_idx = stack.pop()`**
* Extrae (saca) el índice de la cima de la pila (`top_idx`). Esta es la barra cuya área máxima estamos a punto de calcular.


* **`height = H[top_idx]`**
* Obtiene la altura de esa barra extraída, que servirá como la altura fija del rectángulo evaluado.


* **`width = i if not stack else (i - stack[-1] - 1)`**
* Calcula el ancho del rectángulo para la barra en `top_idx`:
* Si la pila quedó vacía (`if not stack`), significa que esta barra fue la más baja de todas las vistas hasta ahora, por lo que puede extenderse desde el inicio ($0$) hasta $n$ (o el índice actual $i$), dándole un ancho de $i$.
* Si la pila **no** está vacía, el límite izquierdo está delimitado por el nuevo índice que quedó en la cima de la pila (`stack[-1]`). El ancho se calcula como la distancia entre el índice actual $i$ y el nuevo tope de la pila menos uno: `i - stack[-1] - 1`.




* **`max_area = max(max_area, height * width)`**
* Multiplica la altura por el ancho (`height * width`) para obtener el área de ese rectángulo y actualiza `max_area` si este valor supera al máximo previo.


* **`stack.append(i)`**
* Una vez procesadas las barras más altas que bloqueaban la extensión, inserta el índice actual $i$ en la pila para mantener la propiedad monótona creciente.


* **`return max_area`**
* Al finalizar el bucle, retorna el área máxima global encontrada tras $\mathcal{O}(n)$ operaciones.



---

¿Te queda alguna duda sobre cómo interactúan los límites de la pila o prefieres que veamos un ejemplo numérico paso a paso con un arreglo específico?