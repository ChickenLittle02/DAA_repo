# Ejercicio 10 — Par más cercano en una dimensión

★★ · Conferencias 2 y 5.

## Enunciado

Demuestra \(\Omega(n \log n)\) en árboles de decisión algebraicos por reducción desde distinción de elementos. Después di qué algoritmo de la conferencia 2 rompe la cota, en qué modelo, y adáptalo a una dimensión.

## Solución

Hay \(n \ge 2\) reales \(x_1, \dots, x_n\). Hay que devolver la distancia mínima \(|x_i - x_j|\) con \(i \ne j\), y un par que la alcance.

El modelo de la cota es el árbol de decisión algebraico de la sección 8 de la conferencia 2. Cada nodo interno evalúa el signo de un polinomio de grado acotado en las coordenadas y ramifica en negativo, cero o positivo. El costo es la profundidad: cuántas pruebas se hacen en el peor caso. Comparar dos coordenadas es el signo de \(x_i - x_j\). Comparar dos distancias es el signo de un polinomio de grado 2.

En ese modelo, distinción de elementos —decidir si hay dos iguales— pide \(\Omega(n \log n)\). Es el teorema de Ben-Or (1983), citado en esa sección y no demostrado aquí. Contar las dos respuestas posibles da un solo bit, y un bit no produce esa cota: sale del número de componentes del conjunto «todos distintos», que son \(n!\).

### Cuatro números, a mano

\[
[2,\ 5,\ 5,\ 9].
\]

Las seis distancias son \(|2-5| = 3\), \(|2-5| = 3\), \(|2-9| = 7\), \(|5-5| = 0\), \(|5-9| = 4\) y \(|5-9| = 4\). La mínima es 0. Los dos 5 son el mismo valor.

\[
[2,\ 5,\ 8,\ 9].
\]

Las seis distancias son 3, 6, 7, 3, 4 y 1. La mínima es 1, el par \((8, 9)\). Los cuatro valores son distintos.

En los dos arreglos la distancia mínima es 0 exactamente cuando hay un repetido. El caso general es este argumento, ya sin el 5 ni el 9.

### La reducción

**Teorema.** El par más cercano en la recta pide \(\Omega(n \log n)\) en árboles de decisión algebraicos.

La entrada de distinción de elementos ya es una entrada del par más cercano: los mismos \(n\) reales. Copiarlos cuesta \(O(n)\) y no evalúa ningún signo. La distancia mínima es 0 si y solo si dos de ellos son iguales, porque \(|x_i - x_j| = 0\) exactamente cuando \(x_i = x_j\).

En el primer arreglo esa distancia es 0 y hay un repetido. En el segundo es 1 y no lo hay.

Una última prueba mira el signo de la distancia devuelta. Si el par más cercano tuviera un árbol de profundidad \(T(n) = o(n \log n)\), distinguiría elementos en profundidad \(T(n) + 1\), que sigue siendo \(o(n \log n)\). Eso contradice a Ben-Or.

En el plano, la sección 8 hace lo mismo poniendo cada real en \((x_i, 0)\). Sobre la recta esa coordenada de más no hace falta: la entrada ya está en la recta. La reducción se lee hacia las cotas. Un algoritmo bueno para el par más cercano daría uno bueno para distinguir elementos, así que la cota de distinguir elementos pasa al par más cercano.

### Ordenar y mirar vecinos

En el mismo modelo hay un algoritmo que alcanza el orden de la cota. Es el de la sección 3. Si \(x_1 \le \dots \le x_n\), algún par más cercano es consecutivo: con \(j > i + 1\) se tiene \(x_j - x_i \ge x_j - x_{i+1}\), y repetir el paso llega a un hueco. El algoritmo ordena y se queda con el hueco mínimo.

Los cinco números de abajo, ya ordenados, son \([0,\ 2,\ 3,\ 8,\ 11]\). Los huecos miden 2, 1, 5 y 3. El mínimo es 1, el par \((2, 3)\). \(\Phi\) es la cantidad de huecos que faltan.

| hueco | valor | \(\Phi\) después | mejor |
|---:|---:|---:|---|
| \(2 - 0\) | 2 | 3 | 2, el par \((0, 2)\) |
| \(3 - 2\) | 1 | 2 | 1, el par \((2, 3)\) |
| \(8 - 3\) | 5 | 1 | sigue 1 |
| \(11 - 8\) | 3 | 0 | sigue 1 |

Son \(n - 1 = 4\) huecos. El caso general es esta pasada, ya sin el 1 ni el 3.

**Invariante.** Después de mirar los primeros \(k\) huecos, el par guardado es un par más cercano de \(s_1, \dots, s_{k+1}\).

*Inicialización.* \(k = 1\). El único par es \((s_1, s_2)\). En el ejemplo, \((0, 2)\), y \(\Phi = 3\).

*Mantenimiento.* El hueco \(k+1\) se compara con el mínimo de los anteriores. El menor de los dos es el mínimo de los primeros \(k+1\) huecos. Por el lema, ese hueco es un par más cercano del prefijo. En el ejemplo, el segundo hueco baja el mínimo de 2 a 1.

*Conclusión.* \(k = n - 1\) y \(\Phi = 0\). Se miraron todos los huecos, y el par guardado es un par más cercano de los \(n\).

**Potencial.** \(\Phi = (n - 1) - k\). Empieza en \(n - 2\) al salir de la inicialización, baja en 1 por hueco y acaba en 0. El recorrido de los huecos termina.

Ordenar cuesta \(O(n \log n)\) pruebas de signo de \(x_i - x_j\), y los huecos son otras \(n - 1\). El total es \(O(n \log n)\) en el árbol algebraico. La cota de la reducción es \(\Omega(n \log n)\). Coinciden en el orden: en ese modelo, ordenar y mirar vecinos es óptimo. Medido contra \(n\), es polinomial en \(n\).

Ese algoritmo no rompe la cota. Vive dentro del árbol.

### La rejilla, en la recta

El que baja de \(\Omega(n \log n)\) es el aleatorio de la sección 9, el de Rabin y la versión de Kleinberg y Tardos. En el plano inserta los puntos en orden aleatorio y los guarda en una rejilla de lado \(\delta/2\), con la parte entera como clave de una tabla hash. El costo esperado es lineal. En la recta la rejilla es una partición en intervalos de ese largo. La celda de \(x\) es

\[
\left\lfloor \frac{x}{\delta/2} \right\rfloor.
\]

El bloque que hay que mirar deja de ser de \(5 \times 5\) y pasa a ser de 5 celdas: la de \(x\) y dos a cada lado.

```python
import math

def par_mas_cercano(pts):
    a, b = pts[0], pts[1]
    delta = abs(a - b)
    par = (a, b)
    if delta == 0:
        return 0.0, par

    def celda(x):
        return math.floor(x / (delta / 2))

    rejilla = {celda(a): a, celda(b): b}
    for i in range(2, len(pts)):
        p = pts[i]
        c = celda(p)
        mejor, otro = delta, None
        for dx in (-2, -1, 0, 1, 2):
            q = rejilla.get(c + dx)
            if q is not None and abs(p - q) < mejor:
                mejor, otro = abs(p - q), q
        if otro is not None:
            delta, par = mejor, (p, otro)
            if delta == 0:
                return 0.0, par
            rejilla = {celda(q): q for q in pts[: i + 1]}
        else:
            rejilla[c] = p
    return delta, par
```

`celda` lee el \(\delta\) vigente: al reconstruir, la clave usa el lado nuevo. Una lectura es mirar una celda del bloque. Una escritura es guardar un punto. Las dos cuestan 1 en el modelo de la sección 9.

### Los cinco, a mano

\[
0,\ 8,\ 2,\ 11,\ 3.
\]

\(n = 5\). \(\Phi = n - i\), con \(i\) la cantidad ya insertada. Ordenados, el par es \((2, 3)\), a distancia 1: es la pasada de los huecos de arriba.

| paso | entra | \(i\) | \(\Phi\) | \(\delta\) | lado | celda | en el bloque | escrituras |
|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 0 | 0 y 8 | 2 | 3 | 8 | 4 | 0 y 2 | — | 2 |
| 1 | 2 | 3 | 2 | 2 | 1 | 0 | el 0 a distancia 2, el 8 a distancia 6 | 3 |
| 2 | 11 | 4 | 1 | 2 | 1 | 11 | las cinco celdas vacías | 1 |
| 3 | 3 | 5 | 0 | 1 | \(1/2\) | 3 | el 2 a distancia 1 | 5 |

Al abrir, \(\lfloor 0/4 \rfloor = 0\) y \(\lfloor 8/4 \rfloor = 2\). El 2 cae en la celda 0, que ya tiene al 0, y la distancia 2 baja a \(\delta\). La rejilla nueva, de lado 1, guarda 0, 2 y 8 en las celdas 0, 2 y 8. El 11 cae en la celda 11. El bloque 9..13 está vacío: el 8 está en la celda 8, a tres celdas, y \(|11 - 8| = 6\), que no mejora el 2. Se escribe una celda. El 3 cae en la celda 3. En el bloque está el 2, a distancia 1, y \(\delta\) baja a 1. La última rejilla, de lado \(1/2\), es

\[
0 \mapsto 0,\quad 4 \mapsto 2,\quad 6 \mapsto 3,\quad 16 \mapsto 8,\quad 22 \mapsto 11.
\]

Lecturas: 5 por inserción, 15. Escrituras: \(2 + 3 + 1 + 5 = 11\). Accesos: 26. El paso del 11 escribe 1 y el paso del 3 escribe 5. Una inserción suelta puede ser tan cara como el largo de lo ya insertado, y esta corrida entera hace 26.

El mismo algoritmo, con un repetido, para al llegar a distancia 0. \([0,\ 6,\ 4,\ 4]\).

| paso | entra | \(i\) | \(\Phi\) | \(\delta\) | qué pasa |
|---:|---:|---:|---:|---:|---|
| 0 | 0 y 6 | 2 | 2 | 6 | celdas 0 y 2, lado 3 |
| 1 | 4 | 3 | 1 | 2 | el 6 está a distancia 2, y se reconstruye |
| 2 | 4 | 4 | 0 | 0 | el otro 4 está en la celda 4, y se para |

No se abre una rejilla de lado 0. La distancia 0 es la respuesta, y es el mismo criterio de la reducción: hay un repetido. Son 15 accesos, 10 lecturas y 5 escrituras.

El caso general es esta inserción, ya sin el 8 ni el 3.

### Invariante

Con \(\delta > 0\), después de insertar \(i \ge 2\) puntos: \(\delta\) es la distancia mínima entre ellos, la rejilla tiene lado \(\delta/2\), cada uno está en su celda y cada celda tiene a lo sumo un punto.

*Inicialización.* \(i = 2\) y \(\delta = |x - y|\) para los dos primeros. Si \(\delta = 0\), se devuelve esa distancia: es la mínima posible. Si no, las celdas son \(\lfloor x/(\delta/2) \rfloor\) y \(\lfloor y/(\delta/2) \rfloor\). Dos puntos de la misma celda distarían menos que \(\delta/2\), y estos distan \(\delta\), así que caen en celdas distintas. En el ejemplo, el 0 y el 8, con lado 4.

*Mantenimiento.* El invariante vale al entrar el punto \(p\), con el \(\delta\) de los que ya están. Sea \(s = \delta/2\) y sea \(c\) la celda de \(p\).

Cualquier insertado \(q\) con \(|p - q| < \delta\) cae en \(c-2, \dots, c+2\). Con \(a = p/s\) y \(b = q/s\), esa distancia dice \(|a - b| < 2\). Entonces \(\lfloor a \rfloor - \lfloor b \rfloor < a - b + 1 < 3\). La diferencia de las dos partes enteras es un entero menor que 3, luego vale a lo sumo 2. El bloque de cinco celdas ve a todos los que podrían mejorar a \(\delta\). En el ejemplo, el 3 está en la celda 3 y el 2, a distancia 1, está en la 2. El 8, a distancia 5, está en la 8, fuera del bloque, y no mejora el 2.

El mínimo del bloque, si es menor que \(\delta\), es la nueva distancia: cualquier par que no usa a \(p\) sigue en \(\delta\) o más, y cualquier par que usa a \(p\) y mejora a \(\delta\) apareció en el bloque. Si ese mínimo es 0, se devuelve. Si es \(\delta' > 0\), se rearma la rejilla con lado \(\delta'/2\). Dos de los insertados distan al menos \(\delta'\), y una celda de ese lado mide menos que \(\delta'\), así que cada celda queda con a lo sumo un punto.

Si nadie del bloque mejora a \(\delta\), la celda \(c\) está vacía: un ocupante estaría a menos de \(\delta/2\). Se guarda \(p\) ahí. \(\delta\) sigue igual. En el ejemplo, el 11.

*Conclusión.* Al llegar a \(i = n\), \(\delta\) es la distancia mínima de los \(n\) y el par guardado la alcanza. Si se salió antes, fue porque \(\delta\) llegó a 0, que también es la mínima. En los cinco la conclusión es el par \((2, 3)\), con \(\Phi = 0\). En el repetido, la conclusión es la distancia 0.

### Potencial

\(\Phi = n - i\). Es un entero \(\ge 0\): cuántos puntos siguen afuera.

*Inicialización.* Después de los dos primeros, \(i = 2\) y \(\Phi = n - 2\). En los cinco, 3. Si esos dos coinciden, se devuelve con \(\Phi = n - 2\).

*Mantenimiento.* Cada vuelta inserta un punto, \(i\) sube en 1 y \(\Phi\) baja en 1. En los cinco, 3, 2, 1, 0. Bajar \(\Phi\) en 1 no dice cuánto se escribe: el 11 escribe una celda y el 3 escribe cinco.

*Conclusión.* \(\Phi\) baja desde \(n - 2\), así que hay a lo sumo \(n - 2\) vueltas. Se para al llegar a 0, o antes si la distancia llega a 0. El algoritmo termina.

### Costo

El modelo de esta cuenta es el de la sección 9. Calcular la parte entera cuesta 1, y leer o escribir una celda de la tabla cuesta 1. El árbol algebraico no es la unidad.

Cada inserción lee 5 celdas. Si \(\delta\) no baja, escribe 1. Si baja, reescribe los \(i\) puntos ya insertados: esa vuelta cuesta \(\Theta(i)\). En los cinco, la del 3 escribe 5. Una vuelta suelta puede ser lineal en lo ya visto.

La corrida entera, en esperanza, es lineal. Fijado el conjunto \(S\) de los primeros \(k \ge 2\) puntos del orden aleatorio, \(\delta\) baja al insertar el último si y solo si ese último está en todos los pares que alcanzan la distancia mínima de \(S\). Esos pares comparten entonces un vértice común, o son un solo par. Los puntos que cumplen eso son a lo sumo dos.

Con \([0,\ 5,\ 10]\) la mínima es 5 y la logran \((0, 5)\) y \((5, 10)\). Los dos pares comparten el 5. Poner al 5 al final baja la distancia, de 10 a 5. Poner al 0 al final deja a \((5, 10)\), que ya mide 5. Poner al 10 al final deja a \((0, 5)\). Solo uno de los tres últimos reconstruye, y \(1 \le 2\).

Con \([0,\ 1,\ 4]\) el único par mínimo es \((0, 1)\). Dos de los tres últimos reconstruyen, y la cota 2 se alcanza.

Como el último de \(S\) es uniforme, la probabilidad de reconstruir al pasar a \(k\) puntos es a lo sumo \(2/k\). Sumando,

\[
\sum_{k=3}^{n} \frac{2}{k} = 2\left(H_n - \frac{3}{2}\right) < 2 \ln n.
\]

Cada reconstrucción escribe \(k\) celdas, y \(\dfrac{2}{k} \cdot k = 2\). La esperanza de esas escrituras es \(O(n)\). Las lecturas son a lo sumo \(5(n - 2)\). El costo esperado es \(O(n)\).

La permutación es la que vuelve rara la reconstrucción. Sin ella, el orden \(0,\ 2^{n-2},\ 2^{n-3},\ \dots,\ 1\) reconstruye en las \(n - 2\) inserciones. Con \(n = 5\) es \(0, 8, 4, 2, 1\).

| paso | entra | \(\delta\) | escrituras |
|---:|---:|---:|---:|
| 0 | 0 y 8 | 8 | 2 |
| 1 | 4 | 4 | 3 |
| 2 | 2 | 2 | 4 |
| 3 | 1 | 1 | 5 |

Cada punto nuevo es la mitad de la distancia de 0 al más cercano ya insertado, y esa mitad es estrictamente menor que \(\delta\). Se reconstruye siempre. Las escrituras son \(2 + 3 + 4 + 5 = 14\), que es \(n(n+1)/2 - 1\). Las lecturas son \(5(n-2) = 15\). Los accesos son 29.

En general, al insertar \(2^m\) los puntos ya puestos son \(0\) y \(2^{m+1}, \dots, 2^{n-2}\). La distancia mínima de esos es \(2^{m+1}\), y \(2^m\) queda a la mitad. Pasa para \(m = n-3, \dots, 0\): son \(n - 2\) reconstrucciones y \(n(n+1)/2 - 1\) escrituras. Eso es \(\Theta(n^2)\). La permutación aleatoria es lo que hace que esa corrida sea la excepción, y la esperanza baje a \(O(n)\).

Medido contra \(n\), el costo esperado es \(O(n)\). El algoritmo es polinomial en \(n\).

Hay que leer los \(n\) números en el peor caso. Si una ejecución no consulta \(x_j\) y el mínimo de los demás es \(\delta > 0\), ese \(x_j\) puede colocarse a distancia \(\delta/2\) de uno de ellos: lo ya consultado responde igual, y la distancia mínima baja. En los cinco, no leer el 3 deja la distancia 2 de \(\{0, 2, 8, 11\}\), y el 3 la baja a 1. Hacen falta \(\Omega(n)\) lecturas de la entrada. La esperanza \(O(n)\) tiene el mismo orden: en el modelo de la parte entera y la tabla, el algoritmo es óptimo en el orden.

`par.py` no sortea la traza: es \(0, 8, 2, 11, 3\), y el repetido es \(0, 6, 4, 4\). La tabla de abajo promedia tres permutaciones. Los puntos salen de `random.Random(20261110)`; la permutación \(s\) usa `random.Random(s)` con \(s = 0, 1, 2\). Volver a ejecutarlo imprime esta tabla. El orden de las potencias se recorre hasta \(n = 1000\), y las escrituras coinciden con \(n(n+1)/2 - 1\). En \(n = 10000\) y \(n = 100000\) la columna es esa cuenta.

| \(n\) | reconstrucciones | \(2(H_n - 3/2)\) | \(2 \ln n\) | accesos | accesos/\(n\) | escrituras del orden malo |
|---:|---:|---:|---:|---:|---:|---:|
| 100 | 5.3 | 7.37 | 9.21 | 706 | 7.06 | 5 049 |
| 1 000 | 13.7 | 11.97 | 13.82 | 9 092 | 9.09 | 500 499 |
| 10 000 | 15.0 | 16.58 | 18.42 | 80 633 | 8.06 | 50 004 999 |
| 100 000 | 21.3 | 21.18 | 23.03 | 796 317 | 7.96 | 5 000 049 999 |

La suma \(2(H_n - 3/2)\) es una cota de la esperanza, no de cada permutación. Con tres de ellas, \(n = 1000\) promedia 13.7 y la suma da 11.97. En \(n = 100000\) el promedio es 21.3 y la suma es 21.18. Las cuatro filas quedan por debajo de \(2 \ln n\). El cociente de accesos se queda entre 7 y 10: el total crece como \(n\).

Otras 90 nubes, treinta de cada \(n \in \{8, 20, 40\}\), salen del mismo `random.Random(20261110)` y se barajan con `random.Random(0)`, `random.Random(1)`, … en orden. Las 90 coinciden con la fuerza bruta, y en cada una a lo sumo dos puntos, puestos al final, hacen bajar la distancia.

![A la izquierda, δ en 0, 8, 2, 11, 3: baja a 2 al entrar el 2, se queda en 2 con el 11 y baja a 1 con el 3. A la derecha, accesos por punto. La permutación aleatoria se queda entre 6 y 9. El orden 0, 2^(n−2), …, 1 crece como n, y en 800 va por 405.](costo.png)

### Dónde deja de valer la cota

La cota \(\Omega(n \log n)\) es un teorema sobre árboles de decisión algebraicos. El algoritmo de arriba hace dos cosas que ese árbol no tiene, las de la sección 10.

Calcula \(\lfloor x / (\delta/2) \rfloor\). La parte entera no es un polinomio y no es continua. Un nodo del árbol solo mira el signo de un polinomio.

Usa ese entero como dirección: la tabla se consulta en la celda \(c + dx\). El árbol no tiene direccionamiento. Su única operación es ramificar.

La permutación acota la esperanza de las reconstrucciones en \(O(\log n)\). En un árbol algebraico que además sortea, distinción de elementos sigue pidiendo \(\Omega(n \log n)\): es el resultado de Grigoriev, Karpinski, Meyer auf der Heide y Smolensky (1996) que cita la sección 10. Dentro del árbol, el azar deja la cota en su sitio. De ese modelo salen la parte entera y la tabla.

Por eso no hay contradicción con Ben-Or. Ordenar y mirar vecinos es óptimo en el árbol, con \(\Theta(n \log n)\). La rejilla, en el modelo de la sección 9, tiene esperanza \(O(n)\). Guardar el valor crudo en una tabla hash distingue el caso de distancia 0, que es distinción de elementos, y no busca un par a distancia positiva. La clave \(\lfloor x / (\delta/2) \rfloor\) es la adaptación que encuentra ese par.

`par.html` abre en \(0, 8, 2, 11, 3\). Cada paso es una fila de la primera tabla: la celda, el bloque, \(\delta\) y \(\Phi\). El repetido y el orden \(0, 8, 4, 2, 1\) usan los mismos enteros.
