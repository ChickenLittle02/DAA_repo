# Ejercicio 12 — Gale-Shapley con listas incompletas

★★★ · Conferencia 3.

## Enunciado

Cada proponente lista solo a algunos receptores, y prefiere quedarse solo antes que con uno que no listó. Adapta el algoritmo, su potencial y la definición de pareja bloqueante. ¿Sigue siendo estable el resultado? Demuéstralo.

## Solución

El algoritmo es el de la sección 7 de la conferencia 3, con las listas cortadas. Un proponente libre le propone al siguiente de su propia lista, y si se le acaba se queda solo. Un receptor rechaza a quien no está en la suya, aunque él esté libre: prefiere quedarse solo. Si el que llega está en la lista y es mejor que su pareja actual, o si está libre y lo lista, lo acepta, y la pareja anterior queda libre.

Quedarse solo cuenta como opción. Está por debajo de todos los que figuran en la lista y por encima de los que no figuran. La precondición es que cada lista es un orden estricto, sin repetidos, y solo nombra gente del otro lado. La postcondición es un emparejamiento, no necesariamente perfecto, sin parejas bloqueantes. El modelo cuenta propuestas. Con la tabla de rangos, mirar si un receptor prefiere a un pretendiente es una lectura.

```python
def gale_shapley(pref_a, pref_b):
    rango = [{a: i for i, a in enumerate(lista)} for lista in pref_b]
    siguiente = [0] * len(pref_a)
    pareja_de_b = [None] * len(pref_b)
    pareja_de_a = [None] * len(pref_a)
    libres = deque(a for a in range(len(pref_a)) if pref_a[a])

    while libres:
        a = libres.popleft()                    # cola, como en la sección 7
        b = pref_a[a][siguiente[a]]
        siguiente[a] += 1
        actual = pareja_de_b[b]
        if a not in rango[b]:
            acepta = False                       # prefiere quedarse solo
        else:
            acepta = actual is None or rango[b][a] < rango[b][actual]
        if acepta:
            if actual is not None:
                pareja_de_a[actual] = None
                if siguiente[actual] < len(pref_a[actual]):
                    libres.append(actual)
            pareja_de_b[b] = a
            pareja_de_a[a] = b
        elif siguiente[a] < len(pref_a[a]):
            libres.append(a)
    return pareja_de_a
```

\(\Phi\) es el número de propuestas que todavía se pueden hacer: la suma, sobre los proponentes, de lo que les queda de lista. En el código es \(\sum_a\bigl(\lvert \mathrm{pref}_a[a]\rvert - \mathrm{siguiente}[a]\bigr)\).

### La instancia, propuesta por propuesta

\[
\begin{align*}
a_1&: b_1 > b_2, & b_1&: a_2 > a_1, \\
a_2&: b_1 > b_2, & b_2&: a_1 > a_3 > a_2, \\
a_3&: b_2 > b_1, & b_3&: a_3.
\end{align*}
\]

\(a_3\) no lista a \(b_3\), y \(b_1\) no lista a \(a_3\). Los dos prefieren quedarse solos antes que esa pareja. Las listas de los proponentes suman \(2+2+2 = 6\) entradas, así que \(\Phi\) empieza en 6. La cola de libres empieza \(a_1, a_2, a_3\).

| paso | propone | a | tenía | se queda con | \(\Phi\) | qué pasa |
|---:|---|---|---|---|---:|---|
| 1 | \(a_1\) | \(b_1\) | — | \(a_1\) | 5 | acepta |
| 2 | \(a_2\) | \(b_1\) | \(a_1\) | \(a_2\) | 4 | cambia |
| 3 | \(a_3\) | \(b_2\) | — | \(a_3\) | 3 | acepta |
| 4 | \(a_1\) | \(b_2\) | \(a_3\) | \(a_1\) | 2 | cambia |
| 5 | \(a_3\) | \(b_1\) | \(a_2\) | \(a_2\) | 1 | rechaza: no lo lista |

El resultado es \(a_1\)–\(b_2\), \(a_2\)–\(b_1\), \(a_3\) solo y \(b_3\) solo. \(\Phi\) termina en 1: a \(a_2\) le queda \(b_2\) en la lista, y no le propone porque ya no está libre. La tabla es la de `gale.py`. La página recorre estos cinco pasos y deja los mismos números. El caso general es esta ejecución, ya sin estos nombres.

Antes de mirar el resultado, el mismo enunciado de pareja bloqueante se ve en otro emparejamiento de esta instancia: \(a_1\)–\(b_1\), \(a_3\)–\(b_2\) y \(a_2\) solo. \(a_2\) lista a \(b_1\) y está solo, así que prefiere \(b_1\) a quedarse solo. \(b_1\) lista a \(a_2\) por encima de \(a_1\). Los dos se prefieren por encima de lo que tienen, y \((a_2, b_1)\) bloquea. `gale.py` marca ese único par.

Sobre el resultado del algoritmo, los siete pares que no están juntos quedan así. Ninguno bloquea.

| par | por qué no bloquea |
|---|---|
| \(a_1, b_1\) | \(b_1\) no lo prefiere a lo que tiene |
| \(a_1, b_3\) | ninguno prefiere al otro |
| \(a_2, b_2\) | ninguno prefiere al otro |
| \(a_2, b_3\) | ninguno prefiere al otro |
| \(a_3, b_1\) | \(b_1\) no lo prefiere a lo que tiene |
| \(a_3, b_2\) | \(b_2\) no lo prefiere a lo que tiene |
| \(a_3, b_3\) | \(a_3\) no lo prefiere a lo que tiene |

En \(a_2, b_2\) los dos ya tienen a alguien mejor: \(a_2\) está con \(b_1\) y \(b_2\) está con \(a_1\). En \(a_3, b_1\), \(a_3\) sí lo preferiría a quedarse solo, y \(b_1\) no lo lista. En \(a_3, b_3\) pasa al revés: \(b_3\) lo preferiría, y \(a_3\) no lo lista.

### Invariante

Después de cada propuesta, y también al empezar:

1. Lo comprometido es un emparejamiento. Cada persona tiene a lo sumo una pareja, las dos se apuntan, y cada una figura en la lista de la otra.
2. Si un receptor está comprometido, su pareja es la mejor propuesta que ha recibido entre la gente de su lista. Desde entonces no vuelve a quedar libre, y su pareja solo mejora.
3. El proponente \(a\) ya le propuso exactamente a los primeros \(\mathrm{siguiente}[a]\) receptores de su lista, en ese orden, y a nadie más.

*Inicialización.* \(\mathrm{siguiente}[a] = 0\) y nadie está comprometido. Las tres frases valen vacías. En el ejemplo, \(\Phi = 6\) y las tres listas siguen enteras.

*Mantenimiento.* El invariante vale al empezar la vuelta. Sale un proponente libre \(a\) al que le queda lista, le propone al siguiente \(b\) y \(\mathrm{siguiente}[a]\) avanza. La tercera frase se mantiene, porque esa propuesta es la siguiente de su lista y no propone fuera de ella.

- Si \(b\) no lista a \(a\), lo rechaza. Los compromisos no cambian, y las dos primeras frases siguen. En el paso 5, \(b_1\) rechaza a \(a_3\).
- Si \(b\) lista a \(a\) y está libre, acepta. La pareja nueva está en las dos listas. \(b\) no tenía una propuesta mejor: \(a\) es la mejor que ha recibido. En el paso 1, \(b_1\) acepta a \(a_1\). En el paso 3, \(b_2\) acepta a \(a_3\).
- Si \(b\) lista a \(a\) y lo prefiere a su pareja \(a'\), cambia. \(a'\) queda libre. La pareja de \(b\) mejora en su lista, así que sigue comprometido y con alguien mejor. \(a'\) ya había propuesto hasta esa pareja, y la tercera frase sigue valiendo para él. En el paso 2, \(b_1\) deja a \(a_1\) por \(a_2\). En el paso 4, \(b_2\) deja a \(a_3\) por \(a_1\).
- Si \(b\) prefiere a su pareja actual, rechaza. Los compromisos no cambian. En esta instancia esa rama no sale. El argumento es el mismo: la segunda frase ya decía que la pareja actual era la mejor propuesta, y la nueva es peor.

*Conclusión.* El ciclo sale cuando no queda un proponente libre con lista. Por la primera frase hay un emparejamiento, y puede dejar gente sola. Por la tercera, quien está solo ya fue rechazado por todos los de su lista. Por la segunda, cada receptor comprometido se quedó con la mejor propuesta que recibió de su lista. En el ejemplo, \(a_1\) está con \(b_2\), \(a_2\) con \(b_1\), y \(a_3\) y \(b_3\) están solos.

Ese final solo es posible porque las listas no cubren a todo el mundo. En la sección 7, un proponente libre que ya les propuso a los \(n\) receptores obligaba a los \(n\) receptores a estar comprometidos, y sobraba una persona. Aquí, en el paso 5, \(a_3\) está libre y se le acabó la lista, pero solo les propuso a \(b_2\) y a \(b_1\). \(b_3\) no recibió a nadie. \(a_3\) se queda solo, y el emparejamiento no tiene que ser perfecto.

### Potencial

\(\Phi = \sum_a \bigl(\lvert \mathrm{pref}_a[a]\rvert - \mathrm{siguiente}[a]\bigr)\). Es un entero, el número de propuestas que todavía se pueden hacer. \(L_a\) es el total de entradas de los proponentes.

*Inicialización.* \(\mathrm{siguiente}[a] = 0\) y \(\Phi = L_a\). En el ejemplo, \(L_a = 6\).

*Mantenimiento.* Cada vuelta hace una propuesta que no se había hecho: \(\mathrm{siguiente}[a]\) solo avanza, y avanza sobre la lista de \(a\). \(\Phi\) baja en 1. En el ejemplo baja 6, 5, 4, 3, 2, 1.

*Conclusión.* \(\Phi\) se mantiene \(\ge 0\). El ciclo da a lo sumo \(L_a\) vueltas y termina. Puede parar con \(\Phi > 0\), porque un proponente comprometido no gasta el resto de su lista. En el ejemplo sobra la propuesta de \(a_2\) a \(b_2\).

### Pareja bloqueante, y la estabilidad

\((a, b)\) bloquea el emparejamiento si no están juntos y los dos se prefieren por encima de lo que tienen. Lo que tiene una persona sola es quedarse sola. Prefiere a cualquiera de su lista antes que eso, y prefiere eso antes que a alguien que no listó. Hace falta que los dos ganen. En el ejemplo, \(b_3\) preferiría a \(a_3\) y \(a_3\) prefiere quedarse solo: \((a_3, b_3)\) no bloquea. \(a_3\) preferiría a \(b_1\) y \(b_1\) no lo lista: \((a_3, b_1)\) tampoco.

**Teorema.** El emparejamiento \(M\) que devuelve el algoritmo es estable.

*Demostración, por primer fallo.* Supongamos que \(M\) tiene una pareja bloqueante \((a, b)\). Los dos se listan, y cada uno prefiere al otro por encima de su pareja o de quedarse solo.

\(a\) propone de arriba hacia abajo. Como prefiere \(b\) a lo que tiene al final, \(b\) está en su lista antes que \(M(a)\), o antes del final de la lista si \(a\) está solo. Por la tercera frase del invariante, \(a\) le propuso a \(b\). Esa propuesta no es la pareja final, así que \(b\) la rechazó, en el acto o más tarde, al irse con alguien mejor. Ese rechazo es el primer momento en que \((a, b)\) deja de poder formarse.

Ahí \(b\) rechazó a \(a\). \(b\) lista a \(a\): si no lo listara, preferiría quedarse solo antes que irse con \(a\), y el par no bloquearía. El rechazo fue entonces a cambio de algún \(a'\) al que \(b\) prefiere. Por la segunda frase, desde ese momento la pareja de \(b\) solo mejora. Al final \(b\) prefiere \(M(b)\) a \(a\). Eso contradice que \(b\) prefiera a \(a\) por encima de lo que tiene.

Tampoco puede terminar solo. Un receptor libre acepta a quien lista, y uno comprometido no vuelve a quedar libre. \(b\), que lista a \(a\), no tiene cómo rechazarlo y acabar solo.

En el ejemplo, \((a_1, b_1)\) es el par que sí se lista y no sale. \(a_1\) le propuso a \(b_1\) en el paso 1. En el paso 2, \(b_1\) lo deja por \(a_2\), a quien prefiere, y ahí se queda. Desde ese rechazo la pareja de \(b_1\) no empeora, y \(b_1\) prefiere \(a_2\) a \(a_1\). El par no bloquea. \((a_3, b_1)\) se cae antes: \(b_1\) no lista a \(a_3\), y la frase «\(b\) lista a \(a\)» no llega a usarse.

El caso general es este argumento, ya sin el paso 2 ni el paso 5.

### Costo

\(L_a\) es el número de entradas de los proponentes y \(L_b\) el de los receptores. \(L = L_a + L_b\) es el tamaño de la entrada. En el ejemplo, \(L_a = 6\), \(L_b = 2+3+1 = 6\) y \(L = 12\).

Armar la tabla de rangos lee cada entrada de los receptores una vez. Con ella, cada propuesta decide en \(O(1)\) si el receptor acepta. El potencial baja en 1 por propuesta, así que hay a lo sumo \(L_a\) propuestas. El total es \(O(L_a + L_b) = O(L)\).

Una propuesta suelta cuesta \(O(1)\). La secuencia entera cuesta \(O(L)\). Las dos cosas van juntas: no hay una vuelta cara escondida en una secuencia barata. Sin la tabla de rangos, cada comparación recorre la lista del receptor, y el peor caso deja de ser lineal en \(L\).

El algoritmo es polinomial. Se mide contra \(L\), el número de entradas de las listas.

La cota \(O(L)\) es un techo del peor caso. En el ejemplo hace 5 propuestas y deja sin proponer la de \(a_2\) a \(b_2\). Si cada proponente es el favorito del primer receptor de su lista, basta una propuesta por persona, y ese número es menor que \(L\). Por eso \(O(L)\) no es una cota mínima que valga en toda entrada.
