# Ejercicio 6

## Enunciado

Implementa el algoritmo de la sección 9, cuenta las reconstrucciones para $n = 10^3, 10^4, 10^5$, promediando 30 órdenes aleatorios por tamaño, y compara con $2H_n - 3$. Después quita la permutación aleatoria. Explica por qué, con puntos uniformes, la cuenta no cambia, y qué clase de entrada sí la cambia (el ejercicio 7 la pide).

## Respuesta

Implementé el algoritmo de la sección 9. Los puntos entran de a uno en una rejilla de celdas de lado $\delta/2$, y cada punto nuevo se busca en el bloque de $5 \times 5$ celdas alrededor de la suya. Si alguno queda más cerca que $\delta$, la distancia mínima baja y se rehace la rejilla con todos los puntos ya insertados. El script está en `ejercicio-6.py`. Las cuentas las corrí en esta máquina. El script genera los puntos del cuadrado, corre el algoritmo y anota cuántas veces rehace la rejilla, con los puntos barajados y sin barajar. La tabla sale de esas cuentas.

Los puntos son uniformes en el cuadrado $[0,1] \times [0,1]$. Para cada tamaño generé 30 conjuntos. En cada uno conté las reconstrucciones dos veces: una después de barajar los puntos, y otra en el orden en que salieron. El promedio, redondeado a dos decimales, fue:

| $n$ | con permutación | sin permutación | $2H_n - 3$ |
|---:|---:|---:|---:|
| $10^3$ | $11{,}80$ | $11{,}90$ | $11{,}97$ |
| $10^4$ | $16{,}63$ | $16{,}17$ | $16{,}58$ |
| $10^5$ | $21{,}40$ | $21{,}00$ | $21{,}18$ |

$2H_n - 3$ es el promedio que predice la sección 9. Cuando entra el punto número $i+1$, y el par más cercano de los puntos ya vistos es único, la rejilla se rehace justamente cuando ese punto es uno de los dos. Con puntos uniformes el par es único, porque dos distancias iguales salen con probabilidad cero. El punto que entra es uno cualquiera de esos $i+1$, así que la probabilidad del paso es $2/(i+1)$. Sumando desde el tercer punto hasta el último queda $2H_n - 3$. En las tres filas, el promedio medido queda a unas décimas de esa cuenta, con la permutación y sin ella. Con 30 órdenes eso es lo esperable: un orden suelto se mueve en unas pocas reconstrucciones, y el promedio de 30 todavía se mueve en décimas.

Sin barajar, el promedio queda en esa misma cuenta. Los puntos uniformes son independientes y salen todos con la misma ley, así que, entre los que ya aparecieron, cualquiera tiene la misma chance de haber sido el último. Esa es la propiedad que pone la probabilidad en $2/(i+1)$. Barajar el conjunto sortea otro orden con la misma propiedad, y la suma de las probabilidades queda en $2H_n - 3$.

La cuenta sube cuando el orden de llegada depende de las posiciones. Hace falta que el punto que entra sea uno de los dos del par más cercano mucho más a menudo que con probabilidad $2/(i+1)$. Cada vez que lo es, $\delta$ baja y la rejilla se rehace. Si eso ocurre en casi todos los pasos, las reconstrucciones crecen con $n$ y el tiempo del algoritmo pasa a ser cuadrático. El ejercicio 7 pide una entrada de ese tipo.
