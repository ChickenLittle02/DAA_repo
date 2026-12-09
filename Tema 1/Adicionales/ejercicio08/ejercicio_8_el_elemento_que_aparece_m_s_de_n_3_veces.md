# Ejercicio 8 — El elemento que aparece más de n/3 veces

★★ · Conferencia 3.

## Enunciado

Generaliza Boyer-Moore con **dos candidatos** para encontrar los elementos que aparecen más de n/3 veces. Enuncia el invariante reforzado y demuéstralo. Después escribe la versión que devuelve los candidatos con contador positivo **sin verificarlos**, y busca un generador de pruebas que no la atrape. Cuidado: el análogo del generador binario de la conferencia 3 sí la atrapa.

## Cómo encajan

El invariante reforzado es el de Misra-Gries con k = 3 escrito como una partición del prefijo (P3): grupos de tres distintos más las copias que anuncian los contadores. De ahí sale, con el conteo de P2, el teorema en un solo sentido, "todo frecuente está en la tabla"; la recíproca es falsa y por eso hace falta la segunda pasada. El atajo la borra, y para decidir qué generador lo atrapa hay que leer bajo qué hipótesis el teorema se vuelve bicondicional (P5). La sorpresa es que la lección de la conferencia 3 se invierte: el alfabeto pequeño, que allí escondía el error, aquí lo destapa.

## Solución

**Problema.** Dado A de n elementos comparables solo por igualdad, devolver todos los elementos que aparecen más de n/3 veces. Modelo: comparaciones por igualdad; memoria estricta O(1).




Para cualquier arreglo $A$ de tamaño $n$, como máximo puede haber dos elementos que aparezcan más de $n/3$ veces, ya que si existieran tres, al sumar sus apariciones superarían el total de $n$ elementos ($3 \times n/3 = n$), lo cual es imposible. A partir de esto, si un elemento aparece $p$ veces con $p > n/3$, al restarle 1 la proporción que se sige cumpliendo es
p-1 > n/3 - 1
p-1 > (n-3)/3, lo que se podría ver como que al tacharlo junto con otros dos elementos distintos nos quedan $n-3$ elementos y al menos $p-1$ copias de él, por lo que su frecuencia sobrevive a la cancelación de ese trío. Esto nos lleva a ver que cualquier arreglo se puede entender como una estructura formada por $g \ge 0$ grupos de tres elementos distintos dos a dos, más las copias que sostienen los dos candidatos finales, $c_1$ y $c_2$, en el fragmento restante.

![Ejemplo de distribución del array](array1.jpeg)


 En la imagen anterior se ve el array dispuesto de manera que se vea el caso que se quiere mostrar, pero de no cumplirse este caso, en todo array permutando sus elementos se podría llegar a que se cumple la proposición anterior


como funciona el algoritmo:

El algoritmo opera en dos fases con espacio continuo $O(1)$:

1. **Primera pasada (Fase de eliminación / Selección de candidatos):**
   * Inicializamos dos candidatos (`c1`, `c2`) vacíos con sus respectivos contadores (`cnt1`, `cnt2`) en $0$.
   * Recorremos el arreglo elemento por elemento:
     * **Coincidencia:** Si el elemento actual es igual a `c1` o `c2`, incrementamos su contador correspondiente en $1$.
     * **Asignación de espacio libre:** Si algún candidato no tiene asignado un elemento (su contador está en $0$), el nuevo elemento ocupa ese lugar con un contador inicial de $1$.
     * **Cancelación de tríos:** Si ambos candidatos están ocupados y el nuevo elemento es distinto a los dos, se resta $1$ a ambos contadores. Esto equivale a **tachar un trío de 3 elementos distintos dos a dos** (una ocurrencia de `c1`, una de `c2` y el elemento actual). Cuando un contador llega a $0$, su casilla de candidato queda libre.

2. **Segunda pasada (Fase de verificación):**
   * La primera pasada únicamente garantiza que **ningún elemento con más de $n/3$ apariciones ha sido descartado**, pero no asegura que los candidatos finales cumplan la condición.
   * Por ello, contamos las frecuencias reales de los dos candidatos resultantes en el arreglo $A$ y conservamos solo aquellos cuya cantidad de apariciones sea estrictamente mayor que $n/3$.




Primero se inicializan 2 contadores y 2 variables que almacenan el elemento de cada contador. Luego se comienza a procesar los elemntos del array, si al procesar el elemento no hay candidatos elegidos, se asume él como uno de los dos candidatos y se le pone como contador 1, si hay solo un candidato elegido y es distinto de él, se asume el elemento como el otro candidato disponible. 
Si ya están elegidos todos loscandidatos y el elemento es distinto a todos ellos, pues se le resta 1 al contador de cada candidato, pues el elemento nuevo junto con 1 frecuencia de el candidato1 y 1 frecuencia del candidato2 forma 1 trío de 3 elementos distintos
**Algoritmo (dos candidatos, dos pasadas, memoria estricta O(1)).**

```python
def mas_de_un_tercio(A):
    c1, c2 = None, None
    cnt1, cnt2 = 0, 0
    
    for x in A:                             # 1ª pasada: cancelar
        if c1 == x:
            cnt1 += 1
        elif c2 == x:
            cnt2 += 1
        elif cnt1 == 0:
            c1, cnt1 = x, 1
        elif cnt2 == 0:
            c2, cnt2 = x, 1
        else:                               # tachar un grupo de 3 distintos
            cnt1 -= 1
            cnt2 -= 1
            if cnt1 == 0:
                c1 = None
            if cnt2 == 0:
                c2 = None
                
    n = len(A)                              # 2ª pasada: verificar
    candidatos = []
    if c1 is not None: 
        candidatos.append(c1)
    if c2 is not None and c2 != c1: 
        candidatos.append(c2)
        
    return sorted([c for c in candidatos if A.count(c) > n // 3])
```

**Invariante reforzado.** Después de procesar el prefijo A[1..i], ese prefijo se puede partir en

> g grupos de **tres** elementos distintos dos a dos, más ĉ(x) copias de cada candidato x de la tabla,

donde ĉ(x) es su contador. En particular i = 3g + Σₓ ĉ(x), y todo contador presente es ≥ 1.

- *Inicialización.* Prefijo vacío, tabla vacía: g = 0 grupos y cero copias, 0 = 3·0 + 0. ✓
- *Mantenimiento.* Sea el invariante cierto para A[1..i] y sea x = A[i+1]. Existen tres ramas:

- *x no es candidato y la tabla tiene menos de 2 pares (es decir, algún contador es 0 / ranura libre).* Entra con contador 1; otra vez una copia nueva. Es el paso 1, y también el 2 y el 6. ✓

![Pasos 1 y 2: A entra en la tabla vacía, y B ocupa la ranura que queda](start_array.jpeg)

![Paso 6: el grupo A B C ya está tachado, c2 está libre y B entra](array3.jpeg)

- *x ya es candidato.* La partición vieja se queda, y ĉ(x) sube en 1. Los grupos no cambian, y 3g + Σĉ sube en 1. Es el paso 5. ✓

![Paso 5: llega otra A y el contador pasa de 1 a 2. El grupo no se toca](array2.jpeg)

- *x no es candidato y la tabla tiene exactamente 2 pares activos.* Los dos contadores son ≥ 1, así que la partición vieja contiene al menos una copia de cada candidato. Tomo una copia de cada uno y le añado x: son tres elementos distintos dos a dos, porque las dos claves son distintas entre sí y x no es ninguna. Ese es un grupo nuevo, g sube en 1, y de cada candidato quedan ĉ − 1 copias, que es lo que el algoritmo deja (y las claves que llegan a 0 se borran con sus 0 copias). La cuenta cuadra: 3(g+1) + (Σĉ − 2) = 3g + Σĉ + 1. Es el paso 3: llega C y se cancela el trío A, B, C. Los dos contadores eran 1, así que bajan a 0 y las ranuras quedan libres. ✓

![Paso 3: A, B y C forman un grupo de tres. La tabla queda vacía](array_2pares.jpeg)

Si los contadores fueran mayores que 1, bajan en 1 y las claves se quedan. Hace falta otro arreglo para verlo, porque en `A B C A A B` el primer trío vacía la tabla. Con `A A B B` y después una `C`, se tacha una sola `A`, una sola `B` y la `C`. Quedan `A:1` y `B:1`.

![A A B B y luego C: el grupo tiene una sola C, y los contadores no llegan a 0](array_2pares2.jpeg)


- *Conclusión.* Al terminar la primera pasada, A entero se parte en g grupos de tres distintos más ĉ(x) copias de cada candidato, con n = 3g + Σₓ ĉ(x). Sea m con cuenta(m) > n/3 y supongamos que m **no** está en la tabla. Entonces m solo aparece dentro de los grupos, y a lo sumo una vez en cada uno porque sus tres elementos son distintos. Luego

```
cuenta(m)  ≤  g  =  (n − Σₓ ĉ(x)) / 3  ≤  n / 3
```

contra cuenta(m) > n/3. Por tanto:

> **Teorema.** Todo elemento con más de n/3 apariciones está en la tabla al final de la primera pasada.

La implicación va en un solo sentido. La `B` del ejemplo aparece dos veces: una dentro del grupo y una en el contador. El contador dice 1, y esa no es la cuenta real. `B` está en la tabla y no pasa el umbral.

![Dónde está cada letra al terminar: el grupo no cuenta como el contador](array4.jpeg)

La tabla puede guardar a alguien que no llega al umbral. El caso más corto es `a a b`: la tabla acaba en `a:2, b:1`, el umbral es más de `3/3 = 1`, y `b` aparece una sola vez. El atajo devuelve `[a, b]` y lo correcto es `[a]`.

**Costo.** Primera pasada: O(1) comparaciones por elemento (la tabla tiene a lo sumo dos entradas) y a lo sumo 2 decrementos por elemento, O(n) en total. Segunda pasada: dos recorridos para contar, O(n). Memoria estricta O(1). Dos pasadas, y ninguna sobra.

---

## El arreglo de la figura, paso a paso

La primera figura parte `A B C A A B` en un trío `A, B, C` y lo que sobra, `A A B`. Eso es el invariante con números: un grupo y las copias `A:2`, `B:1`. El algoritmo no reordena el arreglo. Descubre el trío cuando llega la `C`, porque en ese momento las dos ranuras están ocupadas por letras distintas.

`n = 6` y el umbral es más de `6/3 = 2`. `A` aparece 3 veces y sí pasa. `B` aparece 2 veces y no pasa. `C` aparece una vez.

`medir.py` recorre el mismo arreglo y comprueba en cada paso que el largo del prefijo es `3g +` la suma de los contadores.

| paso | x | c1 | cnt1 | c2 | cnt2 | g | 3g + copias | qué pasó |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | — | — | 0 | — | 0 | 0 | 0 | inicio |
| 1 | A | A | 1 | — | 0 | 0 | 1 | entra en c1 |
| 2 | B | A | 1 | B | 1 | 0 | 2 | entra en c2 |
| 3 | C | — | 0 | — | 0 | 1 | 3 | trío A, B, C |
| 4 | A | A | 1 | — | 0 | 1 | 4 | entra en c1 |
| 5 | A | A | 2 | — | 0 | 1 | 5 | ya era c1 |
| 6 | B | A | 2 | B | 1 | 1 | 6 | entra en c2 |

Al terminar, el atajo (devolver lo que queda con contador positivo, sin contar) dice `[A, B]`. La segunda pasada cuenta y se queda con `[A]`. Contar el arreglo entero da lo mismo, `[A]`.

Esa corrida es la que abre `simulador_boyer_moore_n_3.html`. El arreglo por defecto es `A, B, C, A, A, B`, y el botón **A, B, C, A, A, B (traza)** lo vuelve a cargar. Las tres fotos son los pasos 2, 3 y 9 de esa página.

En el paso 2 las dos ranuras están llenas. El siguiente elemento es `C`, distinto de las dos.

![Paso 2 del simulador: c1 = A y c2 = B](traza_candidatos.png)

En el paso 3 se cancela el trío. Los contadores bajan a 0, las ranuras quedan libres y a la derecha aparece el trío número 1, `A B C`. `g` pasa de 0 a 1. El umbral, más de 2, ya está escrito; la verificación todavía no corre.

![Paso 3 del simulador: se cancela el trío A, B, C](traza_trio.png)

En el paso 9 la página cuenta a `B`. Aparece 2 veces y el umbral es más de 2, así que no entra. El resultado de la segunda pasada queda en `["A"]`. El atajo, que se habría quedado con los dos candidatos del paso 6, se equivoca en `B`.

![Paso 9 del simulador: B no pasa el umbral](traza_final.png)

## Los dos generadores

El atajo acierta cuando todo lo que queda en la tabla es de verdad frecuente. Falla cuando la tabla guarda a alguien que no llega al umbral. Los dos generadores de abajo se corrieron con `medir.py`.

**El que no atrapa el error.** Planta dos frecuentes. Con `n = 9` el umbral es más de 3, así que mete 4 copias de `s0` y 4 de `s1`, una letra más sacada de `s2`, `s3`, `s4`, y baraja. `s0` y `s1` pasan el umbral, ocupan las dos ranuras y no cabe un tercero: lo que sobra son menos de 4 copias. El teorema dice que los dos frecuentes están en la tabla, y la tabla no tiene otra ranura. El atajo y la cuenta coinciden siempre. Con la semilla 42 el arreglo es

```text
s0 s1 s1 s1 s4 s0 s1 s0 s0
```

El atajo devuelve `[s0, s1]` y la cuenta real también. Este generador no enseña el fallo: nunca le da al atajo un candidato de más.

**El que sí lo atrapa.** Es el análogo del generador binario de la conferencia 3. Allá, con dos símbolos, el atajo de la mayoría no se equivocaba. Acá sí. El caso corto `a a b` ya usa dos letras. Con la semilla 7, el primer arreglo binario de largo 9 en el que el atajo falla es

```text
s1 s0 s1 s0 s0 s0 s1 s0 s0
```

`s0` aparece 6 veces y `s1` aparece 3. Hace falta más de 3, así que solo `s0` es frecuente. El atajo devuelve `[s0, s1]`.

## La tabla de 20 000

Cada fila es una forma de armar arreglos. Para cada forma, y para `n = 9` y `n = 30`, `medir.py` arma 20 000 arreglos con `random.Random(20261108)`. En cada uno compara la lista del atajo con la lista de quienes aparecen más de `n/3` veces, contados en todo el arreglo. El porcentaje es en cuántos de esos 20 000 el atajo no da esa lista.

La versión con la segunda pasada, sobre los mismos arreglos, dio siempre la lista del conteo completo. La demostración de que eso pasa en todo arreglo es el invariante de arriba. La batería comprueba que, en estos 200 000 arreglos, las dos cuentas coincidieron.

| generador | fallos del atajo, n = 9 | fallos del atajo, n = 30 |
| --- | --- | --- |
| alfabeto binario | 50.40 % | 9.52 % |
| alfabeto ternario | 65.76 % | 60.53 % |
| alfabeto de 20 símbolos | 15.30 % | 15.04 % |
| un frecuente plantado | 88.24 % | 77.14 % |
| dos frecuentes plantados | 0.00 % | 0.00 % |

Cómo se lee cada fila:

- **Dos frecuentes plantados.** 0 % en los dos tamaños. No es suerte: hay exactamente dos elementos por encima del umbral y llenan las dos ranuras. Esta fila no sirve para cazar el error.
- **Un frecuente plantado.** Solo se obliga a un elemento, `s0`, con `n//3 + 1` copias. El resto sale de otros cuatro símbolos. La segunda ranura se queda muchas veces con alguien que no llega al umbral. Por eso el atajo falla en el 88 % de los arreglos de largo 9 y en el 77 % de los de largo 30.
- **Alfabeto binario.** Con dos letras y `n = 9`, es fácil que la minoría tenga 3 apariciones o menos y aun así siga en la tabla. Pasa en la mitad de los arreglos. Con `n = 30` las dos letras suelen quedar cerca de `n/2`, y `n/2` sí es más de `n/3`, así que las dos son frecuentes de verdad y el atajo acierta. Los fallos bajan a cerca del 10 %. El generador binario sí atrapa el error. En la conferencia 3, con la mayoría y dos símbolos, una cadena al azar dejaba al atajo en lo correcto. Acá lo deja en lo correcto con más frecuencia cuando `n` crece, y aun así el fallo sigue apareciendo.
- **Alfabeto ternario.** Con tres símbolos es habitual que la tabla conserve a alguien que no llega a un tercio. El porcentaje se queda cerca del 60 % en los dos tamaños.
- **20 símbolos.** Casi nadie se repite lo bastante. La mayoría de las veces los tríos vacían la tabla, y una tabla vacía es la respuesta correcta, porque no hay frecuentes. El 15 % son los arreglos en los que alguien queda en la tabla sin pasar el umbral.

![Porcentaje de fallos del atajo, 20 000 arreglos por barra](fallos_generadores.png)

En el gráfico cada barra es una celda de la tabla. La azul es `n = 9` y la naranja es `n = 30`. La fila de arriba no tiene barra: es el 0 % de los dos frecuentes plantados. La barra azul más larga es un solo frecuente plantado. En el binario se ve el salto de cerca del 50 % a cerca del 10 % cuando `n` pasa de 9 a 30. En el ternario las dos barras se quedan juntas, por encima del 60 %.

Volver a ejecutar `medir.py` imprime esta traza, los dos ejemplos y esta tabla, y rehace el gráfico.
