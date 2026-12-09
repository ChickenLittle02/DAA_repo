# Ejercicio 13 — Splay sobre un camino, accediendo en orden

★★ · Conferencia 4.

## Enunciado

En un splay tree que empieza como un **camino de n nodos** se accede a las claves 1, 2, …, n en ese orden. Acota el costo total con el lema de acceso y la cuenta de la sección 5 de la conferencia 4, compáralo con lo que mide la sección 6, y responde si la cota es ajustada. ## Preguntas que deberías poder responder

**P1.** ¿Cuál es el potencial del splay tree y cuánto vale en un camino de n nodos?

**R1.** Φ = Σ_v r(v), con r(v) = log₂ s(v) y s(v) el tamaño del subárbol de v. En un camino los tamaños son 1, 2, …, n, así que Φ = Σ log₂ i = **log₂(n!) ≈ n log₂ n − 1.44n**, que es el máximo posible: el camino es el árbol más endeudado.

**P2.** ¿Qué dice exactamente el lema de acceso?

**R2.** Que el costo amortizado de hacer splay de x en un árbol de raíz t es a lo sumo **3(r(t) − r(x)) + 1**. Como r(t) = log₂ n y r(x) ≥ 0, cada acceso cuesta a lo sumo 3 log₂ n + 1 amortizado.

**P3.** ¿Qué paso del telescopio hay que pagar aparte aquí, y por qué?

**R3.** Que Φ(D₀) ≠ 0: el árbol inicial ya viene con una deuda de log₂(n!). Como Σcᵢ = Σaᵢ + Φ(D₀) − Φ(D_m), esa deuda inicial se suma a la cota una sola vez. Es el caso que la sección 5 resuelve "pagando aparte".

**P4.** ¿Qué cota total sale de juntar las dos cosas?

**R4.** n·(3 log₂ n + 1) + log₂(n!) − Φ(D_m) ≤ 3n log₂ n + n + n log₂ n = **O(n log n)**.

**P5.** ¿Qué mide la sección 6 sobre esta misma secuencia?

**R5.** Unas 4.2 rotaciones por acceso para n = 100, 200, 400 y 800, sin crecer con n, mientras que log₂ n va de 6.6 a 9.6. Es decir, un costo total **Θ(n)**, no Θ(n log n).

**P6.** ¿Por qué el lema no puede ver eso?

**R6.** Porque es una cota por acceso que vale para **cualquier** clave y cualquier estado, y hay accesos sueltos que de verdad cuestan Θ(n) (el primero, al fondo del camino). Lo que el lema no captura es que esta secuencia concreta es benigna: cada acceso deja el árbol preparado para el siguiente.

 
de las preguntas antes de la solución tengo dudas en por qué las mediciones dan **R5.** Unas 4.2 rotaciones por acceso para n = 100, 200, 400 y 800, sin crecer con n, mientras que log₂ n va de 6.6 a 9.6. Es decir, un costo total **Θ(n)**, no Θ(n log n).
Por que el costo total del que hablan es de O(n)??



**P6.** ¿Por qué el lema no puede ver eso?

**R6.** Porque es una cota por acceso que vale para **cualquier** clave y cualquier estado, y hay accesos sueltos que de verdad cuestan Θ(n) (el primero, al fondo del camino). Lo que el lema no captura es que esta secuencia concreta es benigna: cada acceso deja el árbol preparado para el siguiente.

de esta pregunta también tengo dudas, qué es lo que el lema no puede ver?? por qué dices que hay accesos sueltos que cuestan Θ(n)  y que esos el lema si los coge, cual es la cota de acceso que da el lema y por que es mayor que la que se ve en estos casos??ç





















Aquí tienes el desglose de ambas dudas:

### 1. ¿Por qué en R5 el costo total es $\Theta(n)$ (y por tanto $O(n)$)?

El costo total de una secuencia de operaciones es la suma del costo de cada operación individual. Aquí hay **$n$ accesos en total** (accedemos a $1, 2, \dots, n$).

* **Lo que miden los experimentos:** El promedio de rotaciones por cada acceso se mantiene constante en **$\approx 4.2$ rotaciones**, sin importar si el árbol tiene $100$ u $800$ nodos (es decir, es $O(1)$ por acceso).
* **La multiplicación:** Si haces $n$ accesos y cada uno cuesta en promedio una constante ($4.2$), el costo total de toda la secuencia es:

$$\text{Costo Total} = n \times 4.2 = \Theta(n)$$



**¿Por qué pasa esto estructuralmente en el árbol?**
Imagina que el camino inicial tiene el $n$ en la raíz y el $1$ hasta el fondo a la izquierda.

1. Cuando accedes al **$1$** (el peor caso), haces $\approx n$ rotaciones para subirlo a la raíz. Ese primer acceso es carísimo, **pero** al hacer *splay* del $1$, dejas el árbol casi balanceado y con el **$2$** muy cerca de la nueva raíz.
2. Cuando vas a buscar el **$2$**, está a un par de pasos de distancia, así que cuesta poquísimas rotaciones y, de paso, sube al **$3$** cerca de la cima.
3. De ahí en adelante, cada elemento $i+1$ queda casi "en bandeja" arriba del árbol tras buscar $i$. El costo del primer acceso ($\approx n$) se reparte entre los $n$ accesos siguientes, dejando un promedio constante ($\approx 4.2$) y un total lineal $\Theta(n)$.

---

### 2. ¿Qué es lo que el lema no puede ver y por qué su cota es mayor? (R6)

Para entender esto hay que distinguir dos cosas: la **cota que da el lema** y la **cota simplificada que usamos en R2/R4**.

#### A. ¿Qué cota da exactamente el lema de acceso?

El lema dice que el costo amortizado $a_i$ de acceder a un nodo $x$ es:


$$a_i \le 3(r(t) - r(x)) + 1$$


Donde:

* $t$ es la raíz (cuyo subárbol tiene tamaño $n$, así que $r(t) = \log_2 n$).
* $x$ es el nodo que buscas (cuyo subárbol tiene tamaño $s(x)$).

Como en el peor caso $x$ es una hoja ($s(x) = 1 \implies r(x) = 0$), en **R2** acotamos por arriba diciendo que **todo** acceso cuesta como máximo $3\log_2 n + 1$.

#### B. ¿Por qué esa cota ($O(n \log n)$) es mayor que la realidad ($\Theta(n)$)?

Hay dos razones por las que el análisis de la conferencia sobreestima el costo:

1. **Porque ignora el tamaño real de $x$ en cada paso ($r(x)$):**
Al usar la cota genérica $3\log_2 n + 1$ para cada uno de los $n$ accesos, estás asumiendo que **cada vez** que buscas una clave, esta es una hoja profunda con $r(x) = 0$. En realidad, después del primer acceso, los siguientes elementos ($2, 3, \dots$) quedan muy cerca de la raíz, por lo que sus subárboles $s(x)$ son gigantes (casi de tamaño $n$). Si $s(x) \approx n/2$, entonces $r(t) - r(x) \approx 1$, lo que da un costo amortizado constante ($O(1)$), no $O(\log n)$.
2. **Porque el lema es un análisis de "peor caso amortizado" (agnóstico a la secuencia):**
El lema está diseñado para garantizar que **ninguna secuencia maliciosa** (por ejemplo, buscar siempre el nodo más profundo del árbol una y otra vez) rompa el límite de $O(\log n)$ por operación. Como el lema debe ser cierto para la **peor** secuencia posible, no tiene forma de saber que tú vas a pedir las claves en orden ($1, 2, 3, \dots$), que es un patrón muy favorable conocido como *acceso secuencial* (de hecho, existe un teorema específico para *splay trees* llamado el *Sequential Access Theorem* que demuestra exactamente que acceder de $1$ a $n$ cuesta $O(n)$).

#### C. ¿Por qué dice que "hay accesos sueltos que cuestan $\Theta(n)$ y esos el lema sí los coge"?

Se refiere al **primer acceso** (buscar el $1$).

* **Costo real:** Como el $1$ está al fondo del camino de longitud $n$, subirlo a la raíz toma literalmente $n-1$ rotaciones ($\Theta(n)$).
* **Cómo lo "coge" el lema:** El lema dice que el costo amortizado $a_1$ es $O(\log n)$, aunque el costo real $c_1$ sea $\Theta(n)$. ¿Cómo cuadra esto? Porque $a_1 = c_1 + \Delta\Phi$. El lema logra que $a_1$ sea pequeño ($O(\log n)$) porque **el potencial $\Phi$ cae en picada** ($\Delta\Phi \approx -\Theta(n)$) al destruir el camino y balancear el árbol. Es decir, el lema "paga" ese acceso real de $\Theta(n)$ gastando el potencial acumulado en el árbol inicial ($\Phi(D_0)$ en R3), en lugar de cargárselo al costo amortizado.