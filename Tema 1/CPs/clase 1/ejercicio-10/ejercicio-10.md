# Ejercicio 10

## Enunciado

Mide en Python el tiempo de `x + y` y de `x * y` con enteros de $b$ bits, para $b = 2^6, 2^8, \dots, 2^{20}$. Repite cada medición varias veces y quédate con el mínimo. Grafica en escala log-log y estima la pendiente de cada tramo. ¿Desde qué $b$ deja de ser razonable contar cada operación como $O(1)$? ¿A qué fila de la tabla de la §9 se parece la multiplicación de Python para $b$ grande? Busca en el código fuente de CPython (`Objects/longobject.c`) qué algoritmo usa, y explica con eso la pendiente que mediste.

## Respuesta

Medí la suma y la multiplicación de dos enteros al azar de $b$ bits, con el bit más alto en 1, para $b = 64, 256, 1024, 4096, 16384, 65536, 262144, 1048576$. Cada tamaño lo cronometré varias veces y me quedé con el mínimo. Cuando la operación era muy rápida, repetí el cálculo muchas veces dentro de una misma medición y dividí por esa cantidad, para que el reloj alcanzara a verla. El script está en `ejercicio-10.py`. Las mediciones las corrí en esta máquina, con Python 3.9.7. El script arma los dos enteros de cada tamaño, mide el tiempo mínimo de la suma y de la multiplicación, y dibuja la gráfica. La tabla y las pendientes salen de esas mediciones.

El tiempo mínimo de una operación, en segundos, fue:

| bits | suma | multiplicación |
|---:|---:|---:|
| 64 | $5{,}8 \times 10^{-8}$ | $1{,}1 \times 10^{-7}$ |
| 256 | $6{,}6 \times 10^{-8}$ | $2{,}5 \times 10^{-7}$ |
| 1024 | $1{,}3 \times 10^{-7}$ | $3{,}1 \times 10^{-6}$ |
| 4096 | $2{,}5 \times 10^{-7}$ | $2{,}7 \times 10^{-5}$ |
| 16384 | $6{,}5 \times 10^{-7}$ | $2{,}6 \times 10^{-4}$ |
| 65536 | $2{,}4 \times 10^{-6}$ | $1{,}8 \times 10^{-3}$ |
| 262144 | $9{,}1 \times 10^{-6}$ | $2{,}1 \times 10^{-2}$ |
| 1048576 | $3{,}5 \times 10^{-5}$ | $2{,}1 \times 10^{-1}$ |

La gráfica en escala log-log es `ejercicio-10-grafica.png`.

![Suma y multiplicación en escala log-log](ejercicio-10-grafica.png)

En esa escala, la pendiente de un tramo es cuántas veces se multiplica el tiempo cuando se multiplica el tamaño, leída como potencia. De un $b$ al siguiente el tamaño se multiplica por 4. Las pendientes salieron así:

| tramo | suma | multiplicación |
|---|---:|---:|
| 64 a 256 | 0,1 | 0,6 |
| 256 a 1024 | 0,5 | 1,8 |
| 1024 a 4096 | 0,5 | 1,6 |
| 4096 a 16384 | 0,7 | 1,6 |
| 16384 a 65536 | 0,9 | 1,4 |
| 65536 a 262144 | 0,9 | 1,8 |
| 262144 a 1048576 | 1,0 | 1,7 |

Contar la operación como $O(1)$ es razonable mientras el tiempo no cambia con $b$. En la suma, de 64 a 256 bits el tiempo casi no se mueve. Desde 1024 bits ya sube, y en los tramos grandes la pendiente se acerca a 1. En la multiplicación el tiempo ya se duplica de 64 a 256 bits, y desde 1024 bits crece con claridad. Desde $b = 1024$ ninguna de las dos se puede contar como un paso fijo. La multiplicación deja de serlo un poco antes, en $b = 256$.

Para $b$ grande, la multiplicación no se parece a la fila de la escuela, cuya pendiente sería 2, ni a la de la transformada de Fourier, que se iría acercando a 1. Las pendientes de los tramos grandes se quedan alrededor de 1,6. Esa es la fila de Karatsuba, $O(b^{\log_2 3}) \approx O(b^{1{,}585})$.

En `Objects/longobject.c` de CPython 3.9.7, la misma versión que usé, la multiplicación usa el método de la escuela, de costo cuadrático en la cantidad de dígitos, salvo que los dos números tengan más de 70 dígitos. A partir de ahí usa Karatsuba. Cada dígito interno de este Python tiene 30 bits, así que 70 dígitos son unos 2100 bits. Los tamaños grandes de la tabla están por encima de ese corte. Por eso la pendiente deja de estar cerca de 2 y se queda cerca de 1,6: Karatsuba parte los números y hace tres productos en lugar de cuatro, y ese tres es el que pone el exponente $\log_2 3$.
