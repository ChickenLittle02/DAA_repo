# Ejercicio 3 — Una pila con `minimo` en O(1) peor caso


## Enunciado

Diseña una pila con una operación minimo que cuesta O(1) en el peor caso. Enuncia el invariante que la hace correcta y da el costo de cada operación.

## Solución


Una pila es una estructura de datos lineal que sigue el principio LIFO (Last-In, First-Out, es decir, "el último en entrar es el primero en salir"). En esta estructura el acceso está restringido a un solo extremo, el tope. No se pueden insertar ni eliminar elementos en medio o al final sin vaciar la pila por encima primero. Para la solución del problema se utilizará una estructura de pila con 4 operaciones

push(x): Inserta el elemento x en la parte superior (tope) de la pila.

pop(): Devuelve el elemento que está en la parte superior (tope) de la pila y lo elimina de la misma

tope(), es la única posición accesible de la estructura. En esta posición es donde se insertan los nuevos elementos (push) y desde donde se extraen (pop). Es el "techo" de la pila y siempre apunta al elemento más recientemente añadido.

minimo(),  que devuelve el menor elemento de la pila. 

![Diagrama de la pila](diagrama1.jpeg)



La estructura contará con dos pilas de la misma longitud:

- `S`: los elementos, en orden de llegada.
- `M`: en cada posición, el mínimo del prefijo correspondiente de `S`.
![Diagrama de las dos pilas sincronizadas](diagrama_pila.jpg)


A continuación se muestra una implementación en python de la estructura
```python
class PilaConMinimo:
    def __init__(self):
        self.S, self.M = [], []

    def push(self, x):
        self.S.append(x)
        self.M.append(x if not self.M else min(x, self.M[-1]))   # 1 comparación

    def pop(self):
        self.M.pop()
        return self.S.pop()

    def tope(self):
        return self.S[-1]

    def minimo(self):
        return self.M[-1]          # sin comparaciones
```

**Correctitud (invariante).** Invariante de representación, que vale antes y después de cada operación:

> `|M| = |S|`, y para todo i con 0 ≤ i < |S| se cumple que M[i] es el mínimo de todos los elementos desde j = 0 hasta i de la pila S, `M[i] = mín(S[0], …, S[i])`.

- *Inicialización.* Las dos pilas están vacías: para este caso las longitudes coinciden y la invariante se cumple.
- *Mantenimiento.* Hay tres operaciones que modifican el estado.
  - `push(x)` con pila vacía: queda `S = [x]`, `M = [x]`, y mín(S[0]) = x. ✓
  ![Diagrama de pila inicializada](pila_vacia1.jpg)
  - `push(x)` con pila no vacía de largo k: las posiciones 0..k−1 no se tocan y siguen cumpliendo el invariante por hipótesis. En la posición k se escribe `min(x, M[k−1])`, y por hipótesis M[k−1] = mín(S[0..k−1]), luego el valor escrito es mín(mín(S[0..k−1]), x) = mín(S[0..k]). ✓


![En S entra el 3. En M se escribe mín(3, 2) = 2, no el 3.](pila_nuevo.jpeg)
  - `pop()` quita la última posición de las dos pilas a la vez; las posiciones que quedan no cambiaron de contenido ni de índice, así que siguen cumpliendo la afirmación, y las longitudes siguen iguales. ✓

![Diagrama de pila al hacer pop](pila_pop.jpeg)

  - `tope()` y `minimo()` no modifican el estado, pues tope() y minimo() solo consultan los topes de las dos pilas.

![Diagrama de pila intermedio](diagrama2.jpeg)

- *Conclusión.* Con la pila no vacía de largo k, `minimo()` devuelve `M[k−1]`, que por el invariante es mín(S[0], …, S[k−1]), es decir el mínimo de toda la pila. Es la postcondición pedida.

**Terminación.** No hay ciclos: cada operación es una secuencia fija de accesos y a lo sumo una comparación. Trivialmente termina.

**Costo.**

| operación | comparaciones | accesos a memoria | peor caso |
|---|---|---|---|
| `push(x)` | 1 | O(1) | O(1) |
| `pop()` | 0 | O(1) | O(1) |
| `tope()` | 0 | 1 | O(1) |
| `minimo()` | 0 | 1 | O(1) |

En memoria el algoritmo tiene un costo de 2n palabras con n elementos. Si las pilas se implementan sobre arreglos dinámicos, el `push` vuelve a ser O(1) amortizado, no de peor caso, por lo demostrado en el ejercicio 1 de la conferencia 4, en cambio con bloques enlazados de tamaño fijo el peor caso se conserva en O(1).

**Conclusión.** La estructura cumple lo pedido con una cota de peor caso por operación, no amortizada: ninguna operación difiere trabajo para otra. Pero el precio es un factor 2 de memoria.

## Variante de pares

La primera pila anota en `M` un mínimo por cada elemento. Si el mínimo casi no cambia, esa segunda copia sobra. Esta variante sigue contestando `minimo()` en O(1) en el peor caso, y `M` solo crece cuando aparece un mínimo nuevo.

Cada celda de `M` es un par `(valor, contador)`:

- `valor` es un mínimo que se alcanzó al ir metiendo elementos, de abajo hacia arriba;
- `contador` dice cuántas veces aparece ese valor mientras sigue siendo el mínimo.

Con la pila no vacía, `push(x)` hace una de tres cosas:

1. `x` es menor que el mínimo. Se apila el par `(x, 1)`. Hay un mínimo nuevo.
2. `x` es igual al mínimo. El contador del tope suma 1. No hace falta otra celda.
3. `x` es mayor que el mínimo. `M` no se toca. `x` queda solo en `S`.

`minimo()` lee el valor del tope de `M`. Si `S` está vacía, `M` también.

### El mismo ejemplo, de principio a fin

Meto 5, 8, 5, 3 y 4, en ese orden. El fondo queda abajo y el tope arriba. En verde está lo que acaba de entrar en `S`. En amarillo, lo que cambió en `M`. Si `M` está en gris, ese `push` no la modificó.

![Cinco inserciones seguidas](variante_secuencia.png)

- `push(5)`. No había nada. Queda `S = [5]` y `M = [(5, 1)]`.
- `push(8)`. 8 es mayor que 5. `S` crece y `M` se queda en `[(5, 1)]`.
- `push(5)`. El 5 nuevo es el mínimo otra vez. El contador pasa de 1 a 2: `M = [(5, 2)]`.
- `push(3)`. 3 es menor que 5. Entra el par `(3, 1)`. `M = [(5, 2), (3, 1)]`.
- `push(4)`. 4 es mayor que 3. `M` no cambia.

El 8 y el 4 están en `S` y no suman en ningún contador. Cada uno es mayor que el mínimo de lo que había desde el fondo hasta él.

![Los dos tramos del estado final](variante_segmentos.png)

Ese estado se parte en dos tramos. El del 5 es `[5, 8, 5]`: el mínimo ahí es 5 y aparece dos veces, de ahí el par `(5, 2)`. El 8 está en el tramo y no se cuenta. El del 3 es `[3, 4]`: una copia del 3, y el 4 no se cuenta. El par de arriba, `(3, 1)`, es el mínimo de toda la pila.

### Sacar

Sobre ese estado saco dos veces.

![Dos extracciones](variante_pop.png)

- `pop()` saca el 4. No era el mínimo, así que el contador del 3 no baja y `M` sigue igual.
- `pop()` saca el 3. Era la única copia de ese par: el contador llega a 0, el par se borra y el mínimo que queda es 5. `S = [5, 8, 5]`, y el mínimo de esos tres también es 5.

Si el contador hubiera sido 2 o más, bajaría en 1 y el par seguiría. El mínimo no cambiaría, porque todavía queda una copia.

### Código

```python
class PilaConMinimoContador:
    def __init__(self):
        self.S = []
        self.M = []  # pares [valor, contador]

    def push(self, x):
        self.S.append(x)
        if not self.M or x < self.M[-1][0]:
            self.M.append([x, 1])
        elif x == self.M[-1][0]:
            self.M[-1][1] += 1

    def pop(self):
        if not self.S:
            raise IndexError("pop desde una pila vacía")
        y = self.S.pop()
        if y == self.M[-1][0]:
            self.M[-1][1] -= 1
            if self.M[-1][1] == 0:
                self.M.pop()
        return y

    def tope(self):
        return self.S[-1]

    def minimo(self):
        return self.M[-1][0]
```

### Invariante

Vale antes y después de cada operación. El índice 0 es el fondo y el `n − 1` es el tope, con `n = |S|`.

`M` está vacía exactamente cuando `S` está vacía. Si no, sea `m(i)` el mínimo de `S[0], …, S[i]`, y sea `M = [(v₁, c₁), …, (vₖ, cₖ)]`. Entonces:

1. `v₁ > v₂ > … > vₖ`, y cada contador es al menos 1.
2. El tope de `M` es el mínimo de toda la pila: `vₖ = m(n − 1)`.
3. Hay cortes `0 = p₁ < p₂ < … < pₖ < n` que parten `S` en `k` tramos. El tramo `j` va desde `pⱼ` hasta justo antes de `pⱼ₊₁`, con el convenio `pₖ₊₁ = n`. En ese tramo el mínimo de prefijo es `vⱼ`, y `cⱼ` es cuántas casillas del tramo valen exactamente `vⱼ`.

Una casilla entra en un contador solo cuando el elemento es el mínimo de su prefijo. Si es mayor, se queda en `S` y fuera de `M`. Por eso la suma de los contadores es a lo sumo `n`, no `n`. En el dibujo, 2 + 1 = 3 y `|S| = 5`.

Los cinco `push` y los dos `pop` de arriba son este invariante con números. El caso general es el mismo, sin fijar el 5, el 8 y el 3.

*Inicialización.* Las dos pilas nacen vacías.

*Mantenimiento.* Se asume el invariante en el estado anterior.

- `push(x)` con la pila vacía. Queda `S = [x]` y `M = [(x, 1)]`. Un tramo y una copia. Es el primer cuadro.
- `push(x)` con `x < vₖ`. Los tramos viejos siguen igual: todo lo que ya estaba es `≥ vₖ > x`, así que ninguno de esos mínimos cambia. El elemento nuevo es un tramo de una sola casilla y el código agrega `(x, 1)`. Los valores de `M` siguen bajando, y el mínimo de la pila pasa a ser `x`. Es el `push(3)`.
- `push(x)` con `x = vₖ`. El mínimo de la pila no cambia. El índice nuevo cae en el último tramo y es una copia más de `vₖ`, así que `cₖ` suma 1. Es el segundo `push(5)`.
- `push(x)` con `x > vₖ`. El mínimo no cambia y `x` no es una copia de `vₖ`. El código deja `M` igual. Es el `push(8)` y el `push(4)`.
- `pop()` con la pila no vacía. Sale `y = S[n − 1]`. Por la cláusula 2, `y ≥ vₖ`, y esa casilla está en el último tramo. Los prefijos que quedan atrás no cambian.
  - Si `y > vₖ`, esa casilla no estaba en el contador y `M` no se toca. Como `cₖ ≥ 1`, en la pila sigue habiendo una copia de `vₖ`, así que el mínimo no cambia. Es sacar el 4.
  - Si `y = vₖ`, el contador baja en 1.
    - Si después sigue siendo al menos 1, había otra copia. El tramo no desaparece y el mínimo sigue siendo `vₖ`.
    - Si llega a 0, esa era la única copia. El tramo empezaba en esa casilla, así que era una sola posición. El código borra el par. Si `S` queda vacía, `M` también. Si no, el nuevo tope de `M` es el mínimo de lo que queda. Es sacar el 3.
- `tope()` y `minimo()` no cambian el estado.

*Conclusión.* Con la pila no vacía, `minimo()` devuelve `vₖ`, que es el mínimo de `S`.

### Terminación

Cada operación hace unas pocas comparaciones y toca solo el tope. No hay ciclo ni recursión. Termina.

### Costo de cada operación

| Operación | Comparaciones en el peor caso | Accesos a memoria | Peor caso |
| --- | --- | --- | --- |
| `push(x)` | 2 | O(1) | O(1) |
| `pop()` | 2 | O(1) | O(1) |
| `tope()` | 0 | 1 | O(1) |
| `minimo()` | 0 | 1 | O(1) |

`pop()` compara lo que sale con el valor del tope de `M`. Si coincide, mira además si el contador llegó a 0. Son a lo sumo dos comparaciones. Sigue siendo O(1) en el peor caso: ninguna operación le deja el trabajo a la siguiente.

### Cuánta memoria usa

Cuento palabras. `S` guarda los `n` elementos. Cada par de `M` guarda dos: el valor y el contador.

**Peor caso.** Si la entrada es `n, n−1, …, 1`, cada `push` es un mínimo nuevo y `M` acaba con `n` pares. Son `n` palabras de `S` más `2n` de `M`, o sea `3n`. Ahí la variante gasta más que la primera, que se queda en `2n` pase lo que pase. `analisis_pilas_dinamico.py` mete esa sucesión y mide `3n`. No es una recta dibujada a mano.

**Caso promedio.** Con `n` números distintos puestos en orden aleatorio, un par nuevo aparece cuando el elemento de la posición `i` es menor que todos los anteriores. Entre los `i` primeros, cualquiera puede ser el menor con la misma probabilidad, así que esa chance es `1/i`.

Sea `Iᵢ = 1` si el `i`-ésimo es un mínimo nuevo, y `0` si no. Entonces `E[Iᵢ] = 1/i`. El número de pares es `Rₙ = I₁ + … + Iₙ`, y por la linealidad de la esperanza

\[
E[R_n] = \sum_{i=1}^{n} \frac{1}{i} = H_n.
\]

`Hₙ` es el número armónico. Cumple `Hₙ = ln n + γ + O(1/n)`, con `γ ≈ 0.57721`. La memoria esperada es

\[
n + 2\,E[R_n] = n + 2H_n = n + O(\ln n).
\]

La primera pila, en ese mismo caso, sigue en `2n`.

### Lo que mide el programa

`analisis_pilas_dinamico.py` usa `random.Random(20261111)`. Volver a ejecutarlo da la misma prueba, la misma tabla y el mismo gráfico. Hace tres cosas:

1. Diez mil `push` y `pop` mezclados, con las dos pilas a la vez. En cada paso el tope coincide, el mínimo coincide, y ese mínimo es el de recorrer `S` entero.
2. Para cada `n` de la tabla, cinco secuencias aleatorias y una decreciente. Las palabras se cuentan sobre las pilas ya llenas: `n + |M|` en la primera, `n + 2|M|` en la variante.
3. La columna esperada es `n + 2(ln n + γ)`, la misma cuenta de arriba, sin el término `O(1/n)`.

La corrida imprime:

```text
>>> ¡Prueba de equivalencia funcional con assert superada con éxito! (semilla 20261111, 10000 operaciones; el mínimo se contrastó en cada paso con un recorrido de toda la pila)
```

| n | Alg. 1, promedio | Alg. 1, peor caso | Alg. 2, promedio | Alg. 2, peor caso | Esperado, n + 2Hₙ | ¿Cumple? |
| --- | --- | --- | --- | --- | --- | --- |
| 100 | 200.0 | 200 | 114.0 | 300 | 110.36 | sí |
| 500 | 1000.0 | 1000 | 516.4 | 1500 | 513.58 | sí |
| 1000 | 2000.0 | 2000 | 1019.6 | 3000 | 1014.97 | sí |
| 2500 | 5000.0 | 5000 | 2517.2 | 7500 | 2516.8 | sí |
| 5000 | 10000.0 | 10000 | 5018.8 | 15000 | 5018.19 | sí |
| 10000 | 20000.0 | 20000 | 10016.0 | 30000 | 10019.58 | sí |

La primera pila da `2n` en las dos columnas. La variante da `3n` en la decreciente. El promedio queda al lado de `n + 2Hₙ`: en `n = 100` van 114.0 contra 110.36, y en `n = 10000` van 10016.0 contra 10019.58. La columna esperada usa `ln n + γ`, sin el `1/(2n)` de `Hₙ`; eso cambia la cuenta en una fracción de palabra. Lo que se aparta son las cinco secuencias, y esa diferencia se hace chica al lado de `n`.

![Memoria medida con la semilla 20261111](comparacion_memoria_dinamica.png)

En el gráfico la recta azul es la primera pila. Su peor caso no se dibuja aparte: es la misma recta, `2n`. La roja es la variante con la sucesión decreciente, `3n`, por encima de la azul. La verde es el promedio medido y la naranja es `n + 2Hₙ`. Van juntas, y las dos quedan por debajo de la azul. Con la sucesión decreciente la auxiliar de la variante son `2n` palabras, el doble de la auxiliar de la primera, y el total sube a `3n`. Por eso la primera sigue siendo la que tiene la cota de memoria en el peor caso.

### Conclusión

Las dos contestan `minimo()` en O(1) en el peor caso, y el invariante dice por qué ese valor es el mínimo. La primera usa siempre `2n` palabras. La variante usa `3n` cuando cada elemento es un mínimo nuevo, y `n + O(ln n)` cuando el orden es aleatorio.
