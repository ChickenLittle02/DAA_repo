# Ejercicio 5 — Detección de ciclos, Floyd

★★ · Conferencia 3.

## Enunciado

En una lista enlazada, dos punteros avanzan a velocidades 1 y 2. Demuestra que se encuentran si y solo si hay un ciclo, con un invariante, y que el algoritmo termina, con un potencial. Da el costo.

## Solución

Cada nodo tiene un puntero `siguiente`, y leerlo es la operación que se cuenta. El lento avanza un nodo por vuelta y el rápido avanza dos. Se comparan después de mover: empezar en el mismo nodo no es un encuentro. Si el rápido no puede dar dos pasos, la lista se acabó.

```python
def hay_ciclo(inicio, siguiente):
    lento = rapido = inicio
    while rapido is not None and siguiente(rapido) is not None:
        lento = siguiente(lento)
        rapido = siguiente(siguiente(rapido))
        if lento == rapido:
            return True
    return False
```

Una lista con un solo `siguiente` por nodo es una cola de \(\mu\) nodos seguida de un ciclo de largo \(\lambda\), o una cadena hasta el vacío. En el primer caso el largo es \(n = \mu + \lambda\).

### Dos listas de cinco, a mano

Con ciclo, la cola es el nodo 1 y el ciclo es \(2, 3, 4, 5\), de largo 4. El 5 apunta al 2.

| vuelta | lento | rápido | adelanto | \(\Phi\) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 4 |
| 1 | 2 | 3 | 1 | 3 |
| 2 | 3 | 5 | 2 | 2 |
| 3 | 4 | 3 | 3 | 1 |
| 4 | 5 | 5 | 4 | 0 |

En la vuelta 1 el lento entra al ciclo y el rápido ya está un nodo delante. El adelanto sigue 1, 2, 3, 4. El 4 es el largo del ciclo, y ahí los dos están en el 5. \(\Phi\) es lo que le falta a ese adelanto para llegar a 4, y baja uno por vuelta.

Sin ciclo, los mismos cinco nodos, y el 5 apunta al vacío.

| vuelta | lento | rápido | \(\Phi\) |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 5 |
| 1 | 2 | 3 | 3 |
| 2 | 3 | 5 | 1 |

\(\Phi\) es cuántas lecturas le quedan al rápido hasta salir de la lista. Baja de dos en dos: 5, 3, 1. Con \(\Phi = 1\) el rápido está en el 5. Otra vuelta pediría dos lecturas y solo queda la que da vacío, así que el algoritmo para. El lento está en el 3 y el rápido en el 5: no se encontraron.

El caso general es este argumento, ya sin fijar el 5 ni el ciclo de largo 4.

### Invariante

Después de \(t\) vueltas completas, el lento es el nodo a \(t\) aristas del inicio y el rápido es el nodo a \(2t\) aristas del inicio.

*Inicialización.* \(t = 0\). Los dos punteros están en el primer nodo. En las dos listas, el 1.

*Mantenimiento.* La vuelta lee el siguiente del lento una vez y el del rápido dos veces. Las distancias pasan de \(t\) y \(2t\) a \(t+1\) y \(2t+2\).

*Conclusión.* Si en una vuelta \(t \ge 1\) los dos caen en el mismo nodo, el nodo a distancia \(t\) y el nodo a distancia \(2t\) son el mismo. Desde ahí, \(t\) aristas más vuelven a ese nodo: hay un ciclo.

Si no hay ciclo, \(t\) y \(2t\) son nodos distintos mientras los dos existan. En la cadena, la vuelta 1 deja al lento en el 2 y al rápido en el 3; la vuelta 2 los deja en el 3 y en el 5. No coinciden, y la vuelta siguiente ya no cabe.

Si hay ciclo, con cola \(\mu\) y largo \(\lambda\), el encuentro solo puede ocurrir dentro del ciclo: en la cola cada nodo aparece una vez, y mientras el lento siga en la cola el rápido va más adelante. Para \(t \ge \mu\) los dos están en el ciclo. Contando desde la entrada, el lento lleva \(t - \mu\) pasos y el rápido lleva \(2t - \mu\). La diferencia es \(t\): el rápido le saca \(t\) nodos al lento. Ese adelanto crece de uno en uno. Es múltiplo de \(\lambda\) cuando \(t\) lo es, y entonces los dos pisan el mismo nodo.

La primera vuelta así es la primera \(t \ge \mu\), con \(t > 0\), múltiplo de \(\lambda\). Si la cola está vacía, \(t^* = \lambda\). Si no, \(t^* = \lambda \lceil \mu / \lambda \rceil\). En el ejemplo, \(\mu = 1\), \(\lambda = 4\) y \(t^* = 4\), que es la última fila. Ese \(t^*\) cabe en el largo de la lista: con la cola vacía es \(\lambda = n\), y con cola es a lo sumo \(\mu + \lambda = n\).

### Potencial

\(\Phi\) es la distancia que le queda al rápido. Sin ciclo, hasta el final de la lista. Con ciclo, hasta alcanzar al lento.

*Inicialización.* Sin ciclo, \(\Phi = n\): desde el primer nodo hay \(n\) lecturas hasta el vacío. En la cadena, 5. Con ciclo, \(\Phi = t^*\). En el ejemplo, 4. En los dos casos \(\Phi\) empieza entre 1 y \(n\). La cadena de un nodo nace con \(\Phi = 1\) y no da ninguna vuelta.

*Mantenimiento.* Sin ciclo, la vuelta gasta dos lecturas del rápido y \(\Phi\) baja en 2. La guarda solo deja entrar si \(\Phi \ge 2\): hace falta poder leer el siguiente y el de después. Con ciclo, la vuelta suma 1 al adelanto y \(\Phi = t^* - t\) baja en 1. En las tablas, 5, 3, 1 y 4, 3, 2, 1, 0.

*Conclusión.* Sin ciclo, \(\Phi\) baja de 2 en 2 desde \(n\), así que hay a lo sumo \(\lfloor n/2 \rfloor\) vueltas y el rápido llega al tramo final. No hubo encuentro, y el algoritmo devuelve que no hay ciclo. Con ciclo, \(\Phi\) baja de 1 en 1 desde \(t^*\) y en la vuelta \(t^*\) el adelanto es múltiplo de \(\lambda\): los punteros coinciden y el algoritmo devuelve que hay ciclo.

Las dos listas terminan, y los punteros se encuentran exactamente cuando hay un ciclo.

### Costo

Cada vuelta lee tres punteros: uno el lento y dos el rápido. El ejemplo con ciclo hace 4 vueltas y 12 lecturas. La cadena hace 2 vueltas y, al final, una lectura más que ve el vacío del 5: son 7.

El número de vueltas es a lo sumo \(n\), así que las lecturas son a lo sumo \(3n\). `floyd.py` no sortea. Para cada \(n\) de 1 a 64 recorre la cadena y el ciclo de \(n\) nodos que pasa por el inicio, y también todas las colas y ciclos que suman \(n\). Volver a ejecutarlo imprime esta tabla.

| \(n\) | sin ciclo, vueltas | ciclo puro, vueltas | lecturas del ciclo puro |
|---:|---:|---:|---:|
| 1 | 0 | 1 | 3 |
| 2 | 1 | 2 | 6 |
| 3 | 1 | 3 | 9 |
| 4 | 2 | 4 | 12 |
| 5 | 2 | 5 | 15 |
| 8 | 4 | 8 | 24 |
| 16 | 8 | 16 | 48 |
| 32 | 16 | 32 | 96 |
| 64 | 32 | 64 | 192 |

Sin ciclo las vueltas son \(\lfloor n/2 \rfloor\). El ciclo puro hace \(n\) vueltas y \(3n\) lecturas, que es el techo del algoritmo. La fila \(n = 5\) de la cadena es la lista de arriba, con 2 vueltas. El ciclo del ejemplo no es puro: tiene cola, hace 4 vueltas, y queda por debajo de ese techo.

Hace falta mirar los \(n\) punteros. Mientras un algoritmo no haya leído el siguiente de algún nodo, ese siguiente puede ser el vacío o puede cerrar un ciclo, y las dos listas piden respuestas distintas. Cualquier algoritmo correcto hace, en el peor caso, al menos \(n\) lecturas. Floyd llega a \(3n\). Ese \(3n\) es un techo, y las dos cotas son lineales en \(n\): en ese orden el algoritmo es óptimo en el modelo de seguir `siguiente`.

Medido contra \(n\), el número de nodos, el algoritmo hace \(O(n)\) lecturas. Es polinomial en \(n\).

![A la izquierda, Φ en las dos listas de cinco: con ciclo baja 4, 3, 2, 1, 0 y sin ciclo baja 5, 3, 1. A la derecha, las vueltas medidas para n de 1 a 32 caen sobre n en el ciclo puro y sobre ⌊n/2⌋ en la cadena.](pasos.png)

`floyd.html` abre en el ciclo \(1 \to 2 \to 3 \to 4 \to 5 \to 2\). Cada paso es una fila de la primera tabla: los dos punteros, el adelanto y \(\Phi\). El botón de la cadena recorre la segunda tabla, con los mismos enteros.
