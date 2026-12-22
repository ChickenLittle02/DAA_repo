# Ejercicio 3

## Enunciado

Implementa una cola doble (con inserción y extracción por los dos extremos) usando dos pilas, y analízala. ¿Qué hay que cambiar en la mudanza para que siga siendo \(O(1)\) amortizado? Mide el costo real promedio, como en la sección 2, sobre una secuencia que alterne extracciones por los dos extremos, con tu mudanza y con la mudanza ingenua que vuelca la pila entera.

## Respuesta

La cola doble guarda dos pilas, izquierda y derecha. El tope de la izquierda es el extremo izquierdo, y el tope de la derecha es el extremo derecho. Insertar por un extremo es un `push` en esa pila, y cuesta \(1\). Sacar por un extremo es un `pop` de esa pila, y también cuesta \(1\), siempre que la pila no esté vacía. El costo real es la cantidad de `push` y `pop`. El script está en `ejercicio-3.py`. Arma la cola doble con las dos mudanzas, comprueba el contenido contra `deque`, y mide el costo real promedio de una secuencia que alterna extracciones por los dos extremos.

Si hay que sacar por la izquierda y la pila izquierda está vacía, hay que mudar elementos desde la derecha. La mudanza ingenua vuelca la pila derecha entera sobre la izquierda. Eso invierte el orden y deja el extremo izquierdo arriba. Lo mismo, al revés, cuando se saca por la derecha y esa pila está vacía. En la cola de la sección 2 esa mudanza alcanzaba, porque solo se sacaba por un extremo. En la cola doble no alcanza.

La secuencia que lo muestra es esta. Se insertan \(n\) elementos por la derecha. Después se alterna: sacar por la izquierda, insertar otra vez por la izquierda, sacar por la derecha, insertar otra vez por la derecha. Con la mudanza ingenua, cada extracción encuentra vacía la pila de ese lado y vuelca los \(n\) elementos. Cada extracción cuesta \(\Theta(n)\). El promedio no es \(O(1)\).

Lo que hay que cambiar es el reparto. Cuando una pila está vacía y la otra tiene \(k\) elementos, no se vuelca todo hacia el lado vacío. Se deja más o menos la mitad en cada pila, respetando el orden: la mitad izquierda queda en la pila izquierda, con el extremo izquierdo arriba, y la mitad derecha queda en la pila derecha, con el extremo derecho arriba. Para partir así, la mudanza vuelca primero todos los elementos a una pila, aparta la mitad que corresponde en una pila auxiliar, pasa el resto a la otra pila y devuelve la mitad apartada. Esas operaciones de la pila auxiliar también se cuentan. Si \(k = 1\), se muda ese único elemento.

Después de ese reparto, las dos pilas tienen alrededor de \(k/2\) elementos. Para que una vuelva a vaciarse hacen falta muchas extracciones de ese lado. El costo \(\Theta(k)\) del reparto se reparte entre esas extracciones.

El potencial es

\[
\Phi = 8 \cdot \bigl|\,|\text{izquierda}| - |\text{derecha}|\,\bigr|.
\]

Al empezar las dos pilas están vacías y \(\Phi_0 = 0\). El potencial nunca es negativo. Mide el desbalance: si un lado tiene mucho más que el otro, una extracción futura puede tener que mudar.

Una inserción o una extracción que no muda cuesta \(1\) y cambia cada tamaño a lo sumo en \(1\). La diferencia de tamaños cambia a lo sumo en \(1\), así que \(\Phi\) cambia a lo sumo en \(8\). El costo amortizado es a lo sumo \(9\).

Una extracción que encuentra su pila vacía y \(k \ge 2\) elementos en la otra muda y después saca. El volcado cuesta \(2k\). Apartar la mitad, pasar el resto y devolver la mitad cuesta a lo sumo \(3k + 1\). Con el `pop` final, el costo real es a lo sumo \(5k + 2\). Antes, un lado está vacío y el otro tiene \(k\), así que \(\Phi = 8k\). Después del reparto y del `pop`, la diferencia de tamaños es a lo sumo \(1\), y \(\Phi \le 8\). El potencial baja al menos \(8k - 8\). El costo amortizado es a lo sumo \(5k + 2 + 8 - 8k = 10 - 3k\), que para \(k \ge 2\) no pasa de \(4\). Si \(k = 1\), la mudanza cuesta \(2\), el `pop` cuesta \(1\), \(\Phi\) pasa de \(8\) a \(0\), y el amortizado es \(-5\).

En todos los casos el costo amortizado es a lo sumo \(9\). Como \(\Phi_m \ge \Phi_0\), una secuencia de \(m\) operaciones cuesta \(O(m)\). Cada operación es \(O(1)\) amortizado. En la secuencia de 20 000 extracciones e inserciones alternadas, el peor costo amortizado que vi fue \(9\), y el potencial no bajó de \(0\).

Medí el costo real promedio como en la sección 2. La secuencia llena \(n = 1000\) elementos y después da 50 000 vueltas de sacar por la izquierda, insertar por la izquierda, sacar por la derecha e insertar por la derecha. Son 201 000 operaciones. El promedio salió así:

| mudanza | operaciones | la más cara | promedio |
|---|---:|---:|---:|
| a la mitad | \(201000\) | \(5001\) | \(1{,}02\) |
| ingenua | \(201000\) | \(2001\) | \(996{,}02\) |

Con la mudanza a la mitad, el promedio queda en \(1{,}02\). La operación más cara cuesta \(5001\): es el primer reparto de los \(1000\) elementos, y después el costo vuelve a bajar. Con la mudanza ingenua, el promedio queda en \(996{,}02\). Casi cada extracción vuelca alrededor de \(1000\) elementos, y el promedio crece con \(n\).

La misma secuencia, con menos vueltas, para varios tamaños:

| \(n\) | promedio a la mitad | promedio ingenua |
|---:|---:|---:|
| \(100\) | \(1{,}06\) | \(99{,}77\) |
| \(200\) | \(1{,}12\) | \(196{,}12\) |
| \(400\) | \(1{,}24\) | \(381{,}95\) |
| \(800\) | \(1{,}45\) | \(728{,}27\) |

Cuando \(n\) se duplica, el promedio ingenuo casi se duplica. El promedio de la mudanza a la mitad se queda cerca de \(1\).
