# Ejercicio 4 — El contador binario en una máquina de Turing, con potencial

★★ · Conferencias 1 y 4.

## Enunciado

Para la máquina de Turing del ejercicio 7 de la conferencia 1, que suma 1 a un número en binario y devuelve el cabezal al bit menos significativo, demuestra **con un potencial** que n incrementos desde 0 cuestan O(n) pasos en total, aunque uno solo pueda costar Θ(log n). Es la pregunta que la conferencia 1 dejó abierta.


# 1. Descripción de la máquina de Turing

**Modelo y estructura.** Máquina de Turing de una cinta sobre {0, 1, $}, el número en binario con el bit menos significativo a la izquierda y el cabezal sobre él. El costo es el número de pasos. El estado D_i es el contenido de la cinta tras el i-ésimo incremento.

Construiremos una máquina de Turing de una cinta que realiza incrementos de uno sobre un número binario.

Su funcionamiento consiste en:

1. Recibir un número binario en la cinta.
2. Sumarle uno.
3. Resolver los posibles acarreos.
4. Regresar el cabezal a la posición inicial.
5. Detenerse cuando encuentre el delimitador izquierdo `$`.

La máquina utiliza tres estados:

- **q0:** realiza la suma y resuelve los acarreos.
- **q1:** regresa el cabezal hasta el inicio del número.
- **q2:** estado final. La operación ha terminado.


La cinta se inicializa utilizando la siguiente estructura:

```text
$  número binario  $ $ $ $ $ ...
```

El número se representa con el bit menos significativo (LSB) a la izquierda y el más significativo (MSB) a la derecha.

Por ejemplo, el número binario `11100` se representa así:

```text
$ 0 0 1 1 1 $ $ $ $ ...
  ↑
 Cabezal
```

El primer `$` funciona como delimitador izquierdo. Los `$` posteriores al número representan las posiciones vacías disponibles para almacenar nuevos bits.

Esta representación permite que, cuando se produzca un acarreo que aumente la longitud del número, la máquina pueda utilizar directamente la siguiente posición de la cinta.


La máquina comienza con el cabezal sobre el bit menos significativo, es decir, el primer bit situado inmediatamente después del delimitador izquierdo `$`.

Existen tres situaciones posibles:

### Caso 1. El bit actual es 1

Si el cabezal encuentra un `1`, significa que el acarreo debe continuar.

La máquina:

1. Cambia el `1` por `0`.
2. Mueve el cabezal una posición hacia la derecha.
3. Permanece en el estado q0.
4. Continúa buscando el siguiente bit.

Esto sucede porque, en binario:

```text
1 + 1 = 0 (con acarreo de 1)
```

Por tanto, mientras encuentre unos consecutivos, los irá convirtiendo en ceros.

### Caso 2. El bit actual es 0

Si el cabezal encuentra un `0`, significa que el acarreo puede resolverse.

La máquina:

1. Cambia el `0` por `1`.
2. Mueve el cabezal hacia la izquierda.
3. Cambia al estado q1.

Esto ocurre porque:

```text
0 + 1 = 1
```

Ya no existe acarreo, por lo que no es necesario continuar recorriendo el número hacia la derecha.

### Caso 3. El cabezal encuentra $

Si el cabezal encuentra `$` mientras está en q0, significa que todos los bits del número eran `1`.

Por tanto, el incremento necesita agregar un nuevo bit.

La máquina:

1. Sustituye `$` por `1`.
2. Mueve el cabezal hacia la izquierda.
3. Cambia al estado q1.

Por ejemplo:

```text
111 + 1 = 1000
```

En nuestra representación:

```text
Antes:    $ 1 1 1 $ $ $
Después:  $ 0 0 0 1 $ $
```

El nuevo bit se incorpora directamente en la posición vacía siguiente.

### Regreso a la posición inicial

Una vez resuelto el acarreo, la máquina debe regresar al comienzo del número.

Para ello utiliza el estado q1:

1. Si encuentra `0` o `1`, conserva el valor actual.
2. Mueve el cabezal una posición hacia la izquierda.
3. Continúa en q1.
4. Cuando encuentra `$`, mueve el cabezal una posición hacia la derecha (quedando sobre el bit menos significativo), cambia al estado final q2 y se detiene.

De esta manera, el cabezal siempre termina sobre la primera celda del número (el bit menos significativo).

---

# 4. Tabla de transiciones

La máquina utiliza el siguiente conjunto de transiciones:

| Estado actual | Lee | Escribe | Movimiento | Estado siguiente | Descripción |
|---|---|---|---|---|---|
| q0 | 1 | 0 | R | q0 | Convierte el 1 en 0 y continúa el acarreo. |
| q0 | 0 | 1 | L | q1 | Resuelve el acarreo y comienza el regreso. |
| q0 | $ | 1 | L | q1 | Agrega un nuevo bit por desbordamiento. |
| q1 | 0 | 0 | L | q1 | Regresa hacia el inicio. |
| q1 | 1 | 1 | L | q1 | Regresa hacia el inicio. |
| q1 | $ | $ | R | q2 | Alcanza el delimitador, vuelve a la derecha al LSB y termina. |

**Significado de los movimientos:**

- `R`: mueve el cabezal hacia la derecha.
- `L`: mueve el cabezal hacia la izquierda.


![Grafo de la Máquina de Turing](MT_grafo.png)


# 6. Ejemplo de ejecución: sumar 1 a 11100

El número `11100` se representa en la cinta como:

```text
$ 0 0 1 1 1 $ $ $
  ↑
```

El cabezal comienza en q0.

Como el primer bit es `0`, aquí \(k=0\): no hay unos que apagar. Hacen falta dos transiciones.

| Paso | Estado | Cinta (↑ marca el cabezal) | Acción |
|---|---|---|---|
| 0 | q0 | `$ ↑0 0 1 1 1 $` | Comienza sobre el LSB. |
| 1 | q1 | `↑$ 1 0 1 1 1 $` | Escribe 1 y se mueve a la izquierda: el cabezal queda sobre `$`. |
| 2 | q2 | `$ ↑1 0 1 1 1 $` | Lee `$`, se mueve a la derecha y termina sobre el LSB. |

Escribir el 1 y rebotar son un paso cada uno. El costo de este incremento es 2, que es \(2k+2\) con \(k=0\).

El resultado es:

```text
Representación en cinta: $10111$$$
Número binario:          11101
```

Por tanto:

```text
11100 + 1 = 11101
```

# 7. Ejemplo de ejecución: sumar 1 a 111

Este ejemplo permite observar cómo funciona el acarreo y cómo se agrega un nuevo bit.

Representación inicial:

```text
$ 1 1 1 $ $ $
  ↑
```

La máquina comienza en q0.

**Primera iteración:**

Encuentra `1`, lo convierte en `0` y avanza hacia la derecha.

```text
$ 0 1 1 $ $ $
    ↑
```

**Segunda iteración:**

Encuentra otro `1`, lo convierte en `0` y continúa.

```text
$ 0 0 1 $ $ $
      ↑
```

**Tercera iteración:**

Encuentra otro `1`, lo convierte en `0` y continúa.

```text
$ 0 0 0 $ $ $
        ↑
```

**Cuarta iteración:**

Encuentra `$`. Esto significa que todos los bits originales eran unos y que el número necesita un bit adicional.

Lo sustituye por `1` y pasa a q1.

```text
$ 0 0 0 1 $ $
      ↑
```

Finalmente, q1 desplaza el cabezal hacia la izquierda hasta encontrar el delimitador inicial, para luego avanzar 1 posición a la derecha hasta el LSB.

```text
$ 0 0 0 1 $ $
  ↑
```

La máquina termina en q2.

El resultado es:

```text
Representación en cinta: $0001$$$
Número binario:          1000
```

Por tanto:

```text
111 + 1 = 1000
```

## Visualización paso a paso

El archivo `TuringMachineAddN.html` abre en el navegador esta misma máquina. Arranca en la cinta `$0$$$...`, con \(\Phi(D_0)=0\), y ejecuta \(n\) incrementos con las transiciones de la tabla: q0 propaga el acarreo, q1 regresa hacia la izquierda y, al leer `$`, una sola transición pasa a q2 con el cabezal sobre el bit menos significativo.

En cada paso muestra la cinta, el estado activo en el grafo y el potencial \(\Phi=2u\). Al cerrar un incremento muestra \(c_i=2k+2\) y \(a_i=4\). Al terminar los \(n\) incrementos comprueba

\[
\sum c_i+\Phi(D_n)-\Phi(D_0)=\sum a_i
\]

y la cota \(\sum c_i\le 4n\).

Para usarlo, abrir `TuringMachineAddN.html` en el navegador. El valor inicial de \(n\) es 16, el mismo recorrido de la sección 6; se puede cambiar por cualquier entero entre 1 y 64. Pulsar **Iniciar desde 0**. En la barra superior, **Siguiente paso** avanza una transición, **Siguiente +1** salta hasta cerrar el incremento en curso y **Ejecutar todo** reproduce la secuencia. La velocidad se elige junto a \(n\). **Reiniciar** vuelve a \(D_0\) con el \(n\) escrito. Con \(n=16\) el resumen final coincide con la tabla: 62 pasos reales, 64 amortizados y \(\Phi(D_{16})=2\).

# Análisis amortizado del contador binario con máquina de Turing

## 1. Costo real de una operación

Sea \(k\) el número de unos consecutivos que encuentra la máquina comenzando por el bit menos significativo (el bit situado más a la izquierda en nuestra representación).

El costo de un incremento se divide en dos recorridos:

**Primer recorrido: propagación del acarreo (q0).**

- La máquina encuentra \(k\) unos consecutivos y convierte cada uno en cero, avanzando hacia la derecha.
- Después encuentra un cero o un símbolo `$`. En cualquiera de los dos casos escribe un uno y comienza el regreso.

Por tanto, q0 realiza \(k+1\) pasos.

**Segundo recorrido: regreso al inicio (q1).**

La transición de q0 que escribe el 1 ya mueve el cabezal una celda a la izquierda. Ahí empieza q1.

- Recorre hacia la izquierda los \(k\) bits que pasaron de 1 a 0. Son \(k\) pasos, y el cabezal queda sobre el `$` inicial. Si \(k=0\), ya estaba sobre el `$` y este tramo no cuesta ningún paso.
- La transición `q1, $ → $, R, q2` es un solo paso: lee el delimitador, se mueve a la derecha y termina sobre el bit menos significativo. Encontrar el `$` y rebotar no son dos pasos.

q1 hace por tanto \(k+1\) pasos. El costo real de un incremento es:

\[
c=(k+1)+(k+1)
\]

\[
\boxed{c=2k+2}
\]

En el ejemplo `11100` (\(k=0\)) son 2 pasos. En `111 + 1` (\(k=3\)) q0 hace 4 pasos y q1 hace 4 (tres a la izquierda y el rebote): 8 pasos, que es \(2\cdot 3+2\).

El costo depende del número de unos consecutivos que deben procesarse. Si hay muchos unos desde el bit menos significativo, el acarreo necesita recorrerlos todos y posteriormente regresar.

## 2. El potencial

Definimos la función de potencial como:

\[
\boxed{\Phi(D)=2\cdot(\text{número de unos en el número binario})}
\]

El potencial representa una reserva de trabajo acumulado que permitirá compensar el costo de los incrementos que necesiten propagar un acarreo largo.

Se cumplen las dos condiciones necesarias:

- **\(\Phi(D)\geq 0\).** El potencial es dos veces un conteo de unos, por lo que nunca puede ser negativo.
- **\(\Phi(D_0)=0\).** La máquina comienza con el número cero, representado como `$0$$$...`, que no contiene ningún uno.

Por tanto, las condiciones necesarias para aplicar el método del potencial se cumplen.

La suma de los costos amortizados permitirá acotar el costo real total sin tener que analizar individualmente cada incremento.

## 3. Costo amortizado

Recordemos que el costo amortizado se define como:

\[
a_i=c_i+\Delta\Phi_i
\]

donde:

- \(c_i\) es el costo real de la operación.
- \(\Delta\Phi_i=\Phi(D_i)-\Phi(D_{i-1})\) es el cambio del potencial.

Consideremos un incremento que encuentra \(k\) unos consecutivos comenzando por el bit menos significativo.

Durante la operación:

- Los \(k\) unos encontrados se convierten en ceros.
- Se enciende exactamente un nuevo uno, independientemente de si se encontró un cero o un `$`.

Por tanto, si antes del incremento había \(u\) unos, después habrá:

\[
u'=u-k+1
\]

los u unos iniciales, menos los k quitados + 1 uno que se agrega

El cambio del potencial es:

\[
\Delta\Phi=2(u'-u)
\]

Sustituyendo:

\[
\Delta\Phi=2(u-k+1-u)
\]

\[
\boxed{\Delta\Phi=2-2k}
\]

Ahora calculamos el costo amortizado:

\[
a=c+\Delta\Phi
\]

Sustituyendo el costo real y el cambio del potencial:

\[
a=(2k+2)+(2-2k)
\]

Simplificando:

\[
\boxed{a=4}
\]

Por tanto, **cada incremento tiene un costo amortizado constante de 4 pasos**, independientemente de cuántos unos consecutivos tenga que procesar. El factor 2 del potencial paga la ida y la vuelta de cada uno que se apaga; lo que queda son el paso que escribe el nuevo 1, el rebote y los 2 que ese nuevo 1 suma al potencial.

La cantidad \(k\) desaparece de la expresión porque el trabajo adicional de recorrer los unos se compensa con la disminución del potencial acumulado.

## 4. El costo total de n incrementos

Para calcular el costo real de una secuencia de \(n\) incrementos, utilizamos la relación entre el costo real y el amortizado:

\[
a_i=c_i+\Phi(D_i)-\Phi(D_{i-1})
\]

Sumando para las \(n\) operaciones:

\[
\sum_{i=1}^{n}a_i
=
\sum_{i=1}^{n}c_i
+
\Phi(D_n)-\Phi(D_0)
\]

Despejando el costo real total:

\[
\sum_{i=1}^{n}c_i
=
\sum_{i=1}^{n}a_i
+
\Phi(D_0)-\Phi(D_n)
\]

Sabemos que:

- Cada operación tiene costo amortizado 4. Como hay \(n\) incrementos, la suma de los costos amortizados vale exactamente \(4n\):

\[
\sum_{i=1}^{n}a_i=4n
\]

- El potencial inicial es cero, porque se parte del número \(0\), que no contiene ningún uno. Por tanto el término \(\Phi(D_0)\) desaparece de la fórmula:

\[
\Phi(D_0)=0
\]

- El potencial final nunca es negativo, porque \(\Phi\) es el doble de un conteo de unos. Por tanto \(\Phi(D_n)\geq 0\), y el término \(-\Phi(D_n)\) resta una cantidad no negativa (o resta cero). Ese término no puede hacer crecer el costo real:

\[
-\Phi(D_n)\leq 0
\]

Sustituyendo estos tres hechos en la fórmula anterior:

\[
\sum_{i=1}^{n}c_i
=
\sum_{i=1}^{n}a_i
+
\Phi(D_0)-\Phi(D_n)
=
4n+0-\Phi(D_n)
=
4n-\Phi(D_n)
\]

Como \(\Phi(D_n)\geq 0\), restarlo no aumenta el resultado, y el costo real total queda acotado por \(4n\):

\[
\sum_{i=1}^{n}c_i
=
4n-\Phi(D_n)
\leq
4n
\]


Finalmente:

\[
\boxed{\sum_{i=1}^{n}c_i=O(n)}
\]

Además, cada incremento requiere al menos un número constante de pasos, por lo que el costo total también está acotado inferiormente por una función lineal:

\[
\sum_{i=1}^{n}c_i=\Omega(n)
\]

En consecuencia:

\[
\boxed{\sum_{i=1}^{n}c_i=\Theta(n)}
\]

**Conclusión:** realizar \(n\) incrementos consecutivos desde cero requiere un total de \(\Theta(n)\) pasos. La sección 6 recorre los 16 primeros con esta misma máquina y comprueba que el costo real acumulado queda por debajo de \(4n\).

## 5. El peor caso de una sola operación

Aunque el costo amortizado de cada incremento es constante, eso no significa que todas las operaciones individuales tengan un costo constante.

Consideremos el incremento número \(2^k\).

Justo antes de realizarlo, el contador contiene:

\[
2^k-1
\]

En representación binaria, ese número está formado por \(k\) unos consecutivos:

\[
2^k-1=\underbrace{11\ldots11}_{k\text{ unos}}
\]

Por tanto, la máquina debe:

1. Recorrer los \(k\) unos, convirtiéndolos en ceros.
2. Encontrar el siguiente `$` y convertirlo en uno.
3. Regresar al delimitador inicial y avanzar un paso a la derecha.

El costo de esta operación es:

\[
c=2k+2
\]

Como el contador alcanza el valor \(n\) después de \(n\) incrementos, su representación necesita como máximo:

\[
\lfloor\log_2 n\rfloor+1
\]

bits.

El mayor acarreo que puede aparecer durante esos \(n\) incrementos tiene una longitud de \(\lfloor\log_2 n\rfloor\) unos.

Por tanto, el peor caso de una operación individual es:

\[
\boxed{c_{\text{máximo}}=\Theta(\log n)}
\]

No existe contradicción entre este resultado y el costo total \(\Theta(n)\).

Los incrementos que necesitan recorrer muchos unos son poco frecuentes. Por ejemplo, un incremento que necesita procesar \(k\) unos consecutivos ocurre una vez cada \(2^k\) incrementos.

El potencial acumulado durante las operaciones anteriores permite compensar el costo adicional de esos incrementos. La gráfica del potencial, en la sección 6, muestra esas caídas en \(i=2,4,8,16\).

## 6. Comprobación con la máquina (\(n = 16\))

El script `tm_test.py` ejecuta las mismas transiciones de esta máquina, incluido el rebote: cuando q1 lee `$`, se mueve a la derecha y termina sobre el bit menos significativo. Esa corrida también se puede seguir paso a paso en `TuringMachineAddN.html`. El costo que mide es el de las secciones 1 y 3, \(c_i=2k+2\), y el amortizado sale \(a_i=4\) en cada incremento. Parte de \(D_0=0\) (cinta `$0$$$...`) y hace 16 sumas. En cada una cuenta los pasos del cabezal, evalúa \(\Phi=2u\) antes y después, y comprueba \(a_i=c_i+\Delta\Phi_i\).

La corrida comprueba el costo amortizado constante (sección 3), la cota \(\sum c_i\le 4n\) (sección 4) y que los acarreos largos caen en las potencias de 2 y los paga el potencial (sección 5).

### Tabla de los 16 incrementos

Del `0` hasta `10000` (16 en decimal). La columna de costo real es \(2k+2\): el incremento 1, con \(k=0\), cuesta 2 (escribir el 1 y rebotar); el 16, con \(k=4\), cuesta \(2\cdot 4+2=10\). La columna amortizada acumulada es exactamente \(4i\).

| Inc ($i$) | Binario | $k$ (unos apagados) | Costo real ($c_i$) | Real Acumulado ($\sum c_i$) | Potencial $\Phi(\text{antes} \to \text{desp})$ | Amortizado Acumulado ($\sum a_i$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | `1` | 0 | 2 | 2 | $0 \to 2$ | 4 |
| **2** | `10` | 1 | 4 | 6 | $2 \to 2$ | 8 |
| **3** | `11` | 0 | 2 | 8 | $2 \to 4$ | 12 |
| **4** | `100` | 2 | 6 | 14 | $4 \to 2$ | 16 |
| **5** | `101` | 0 | 2 | 16 | $2 \to 4$ | 20 |
| **6** | `110` | 1 | 4 | 20 | $4 \to 4$ | 24 |
| **7** | `111` | 0 | 2 | 22 | $4 \to 6$ | 28 |
| **8** | `1000` | 3 | 8 | 30 | $6 \to 2$ | 32 |
| **9** | `1001` | 0 | 2 | 32 | $2 \to 4$ | 36 |
| **10** | `1010` | 1 | 4 | 36 | $4 \to 4$ | 40 |
| **11** | `1011` | 0 | 2 | 38 | $4 \to 6$ | 44 |
| **12** | `1100` | 2 | 6 | 44 | $6 \to 4$ | 48 |
| **13** | `1101` | 0 | 2 | 46 | $4 \to 6$ | 52 |
| **14** | `1110` | 1 | 4 | 50 | $6 \to 6$ | 56 |
| **15** | `1111` | 0 | 2 | 52 | $6 \to 8$ | 60 |
| **16** | `10000` | 4 | 10 | **62** | $8 \to 2$ | **64** |

---

### Qué comprueba la corrida

En las dos gráficas el eje marca cada incremento, de 0 a 16. Las potencias de 2 (\(1, 2, 4, 8, 16\)) van en naranja: el número del eje, una línea vertical y el punto de la curva.

#### A. El potencial paga los picos

![Evolución del potencial hasta n = 16](turing_potencial_16.png)

En esta gráfica se observa el comportamiento de "diente de sierra" del potencial $\Phi(D) = 2u$:
* **Fase de ahorro (subida escalonada):** Durante los incrementos baratos (cuando el número termina en `0`, como en $i = 1, 3, 5, 7, 15$), la máquina apenas realiza 2 pasos y enciende un nuevo `1`. Esto hace que el potencial suba en $+2$, acumulando crédito para el futuro. El máximo ahorro se alcanza justo antes de las potencias de 2: en $i = 7$ (`111`) llega a $\Phi_7 = 6$, y en $i = 15$ (`1111`) alcanza el pico máximo de $\Phi_{15} = 8$.
* **Fase de gasto (caídas bruscas en $2^k$):** En los incrementos $i = 2, 4, 8, 16$, marcados en naranja junto con $i = 1 = 2^0$, el contador pasa de $2^k - 1$ a $2^k$. En el incremento **16** (de `1111` a `10000`), la máquina enfrenta su peor caso individual: apaga $k = 4$ unos y realiza $c_{16} = 10$ pasos reales. Sin embargo, en ese mismo instante el potencial cae drásticamente de $8$ a $2$ ($\Delta\Phi_{16} = -6$). El crédito acumulado paga el exceso de trabajo, dejando el costo amortizado en $a_{16} = 10 + (-6) = 4$.

#### B. La cota \(4n\)

![Costos acumulados hasta n = 16. La recta azul es la cota 4n.](turing_costos_4n.png)

Esta gráfica demuestra el teorema del análisis amortizado:
* La línea punteada azul, marcada \(4n = 64\) al final, crece como una recta de pendiente 4. Es la **cota superior** de la curva roja del costo real acumulado ($\sum c_i$).
* En los tramos donde la curva roja se aplana (como entre $i = 12$ e $i = 15$), la distancia vertical entre ambas líneas aumenta; esa distancia representa exactamente el potencial acumulado $\Phi(D_i)$ guardado en la cinta.
* Cuando ocurren los saltos verticales en $i = 4, 8, 16$, la curva roja pega un estirón acercándose a la recta azul, pero **nunca la sobrepasa** porque $\Phi(D_i) \ge 0$ siempre.

#### C. La suma telescópica (sección 4)
Al finalizar los $n = 16$ incrementos, se cumple exactamente la identidad telescópica del método del potencial:

$$\sum_{i=1}^{16} c_i + \Phi(D_{16}) - \Phi(D_0) = \sum_{i=1}^{16} a_i$$

Sustituyendo los valores finales de la tabla:

$$62 + 2 - 0 = 64$$

\(64=4\cdot 16\), así que el amortizado acumulado es exactamente la recta de la sección 4. Aunque el incremento 16 cuesta 10 pasos, \(\Theta(\log n)\) para este \(n\), el total de los 16 queda en 62, por debajo de \(4n=64\), y por tanto en \(\Theta(n)\).

## 7. Conclusión

Utilizando la función de potencial:

\[
\boxed{\Phi(D)=2\cdot(\text{número de unos en el número binario})}
\]

demostramos que:

- El potencial siempre es no negativo.
- El potencial inicial es cero.
- Cada incremento tiene un costo amortizado constante de 4, porque el rebote sobre el `$` es un solo paso y el costo real es \(2k+2\).
- Realizar \(n\) incrementos desde cero requiere un costo total de \(\Theta(n)\), acotado por \(4n\).
- El peor caso de un incremento individual sigue siendo \(\Theta(\log n)\).

La corrida de la sección 6, hecha con las mismas transiciones, reproduce esos tres hechos: \(a_i=4\) en los 16 incrementos, \(\sum c_i=62\le 64\), y el pico de 10 pasos en el incremento 16.

Por tanto, aunque una operación individual puede necesitar recorrer varios bits para resolver un acarreo, el costo amortizado por operación permanece constante.

Esto es precisamente lo que estudia el análisis amortizado de la conferencia 4: **no garantiza que cada operación individual sea barata, sino que garantiza que el costo total de una secuencia de operaciones esté acotado.**