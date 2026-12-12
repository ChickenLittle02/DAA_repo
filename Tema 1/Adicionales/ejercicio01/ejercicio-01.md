# Ejercicio 1 — Una computadora mil veces más rápida

★ · Conferencia 1.

## Enunciado

Una computadora mil veces más rápida. ¿Cuánto crece el tamaño de entrada que se resuelve en una hora con un algoritmo \(\Theta(n^2)\)? ¿Y con uno \(\Theta(n \log n)\)? Estima los dos factores.

## Solución

El modelo es el de la sección 7 de la conferencia 1. La máquina hace \(10^9\) operaciones por segundo. Una hora son \(3600\) segundos, así que el presupuesto es

$$3600 \times 10^9 = 3\,600\,000\,000\,000$$

operaciones. El mayor tamaño es el mayor entero \(n\) con \(\mathrm{costo}(n)\) a lo sumo ese presupuesto. Una máquina mil veces más rápida hace, en la misma hora, mil veces esas operaciones. El logaritmo es en base 2, el de la sección 7. La base no cambia la cuenta de \(n \log n\): al pasar a otra base se multiplica por una constante, y esa constante se cancela igual que la del \(\Theta\).

Si el costo es \(c\,f(n)\) y el presupuesto es \(B\), en la máquina lenta cabe el \(n\) con \(c\,f(n) = B\). En la rápida cabe el \(n'\) con \(c\,f(n') = 1000\,B\). La \(c\) se va de los dos lados:

$$f(n') = 1000\, f(n).$$

El factor que pide el enunciado es \(n'/n\).

### Cien operaciones, a mano

Antes de la hora, el mismo argumento con un presupuesto de 100 operaciones. Mil veces ese presupuesto son 100 000 operaciones.

**Cuadrático.** \(n^2 \le 100\) deja \(n = 10\), porque \(10^2 = 100\) y \(11^2 = 121\). En la máquina rápida, \(316^2 = 99\,856 \le 100\,000\) y \(317^2 = 100\,489\) ya no cabe. El tamaño pasa de 10 a 316. El factor es \(316/10 = 31.6\).

**\(n \log_2 n\).** Con \(n = 22\), \(\log_2 22 = 4.459\) y el costo es \(22 \times 4.459 = 98.11 \le 100\). Con \(n = 23\) el costo es \(104.04\), y ya no cabe. En la máquina rápida cabe \(n' = 7\,740\): \(\log_2 7740 = 12.918\) y \(7740 \times 12.918 = 99\,986\). El siguiente, 7 741, cuesta \(100\,000.6\) y se pasa. El tamaño pasa de 22 a 7 740. El factor es

$$7740 / 22 = 351.82.$$

Los dos salen de la misma regla, \(f(n') = 1000\, f(n)\). En el cuadrático el factor ya está al lado de \(\sqrt{1000} = 31.62\). En \(n \log_2 n\) el factor es otro, y es mucho mayor.

### El cuadrático

De \( (n')^2 = 1000\, n^2 \) sale

$$\frac{n'}{n} = \sqrt{1000} = 31.622\ldots$$

El factor no depende de \(n\) ni de la constante escondida en el \(\Theta(n^2)\). En los enteros, \(n\) es el mayor cuyo cuadrado cabe, así que el cociente de los dos enteros queda a una fracción de \(\sqrt{1000}\).

En la hora de la conferencia el presupuesto es \(3.6 \times 10^{12}\). El mayor cuadrado que cabe es \(1\,897\,366^2 = 3\,599\,997\,737\,956\). El siguiente cuadrado ya pasa la hora. En la máquina mil veces más rápida el presupuesto es \(3.6 \times 10^{15}\), y

$$60\,000\,000^2 = 3.6 \times 10^{15}$$

exacto, así que cabe justo \(n' = 60\,000\,000\). El factor es

$$60\,000\,000 / 1\,897\,366 = 31.62.$$

### \(n \log_2 n\)

La ecuación es

$$n' \log_2 n' = 1000\, n \log_2 n.$$

No se despeja \(n'\) con radicales. Si \(r = n'/n\), queda

$$r = \frac{1000}{1 + \log_2 r \,/\, \log_2 n}.$$

El denominador es mayor que 1, así que \(r < 1000\). Y \(\log_2 r\) crece despacio, así que \(r\) se acerca a 1000 cuando \(n\) es grande, y se queda más abajo cuando \(n\) es chico. Por eso el caso de 100 operaciones dio 351.82 y la hora va a dar otro número: el factor depende del \(n\) de la máquina lenta.

`hora.py` busca ese entero con la misma búsqueda de la sección 7. Para la hora,

| costo | máquina lenta | 10 veces más rápida | 1000 veces más rápida | factor a 1000× |
|---|---:|---:|---:|---:|
| \(n^2\) | 1 897 366 | 6 000 000 | 60 000 000 | 31.62 |
| \(n \log_2 n\) | 98 574 774 544 | 906 316 482 853 | 78 008 697 597 778 | 791.37 |

En la lenta, \(\log_2(98\,574\,774\,544) = 36.520\) y el costo es \(3.599999999965 \times 10^{12}\), justo debajo de la hora. El tamaño siguiente ya la pasa. En la rápida, \(n' = 78\,008\,697\,597\,778\) llena \(3.6 \times 10^{15}\) y el siguiente se pasa. El factor es \(791.37\).

La fórmula de \(r\) cierra esa cuenta. Con \(r = 791.37\) y \(\log_2 n = 36.520\),

$$\log_2 r = 9.628, \qquad 1 + \frac{9.628}{36.520} = 1.2636, \qquad \frac{1000}{1.2636} = 791.37.$$

La columna de 10 veces es el mismo cálculo con \(k = 10\): el cuadrático crece \(\sqrt{10} = 3.16\), de 1 897 366 a 6 000 000, y \(n \log_2 n\) crece 9.19. El lineal, que la sección 7 pone al lado, crecería exactamente por \(k\).

Los dos factores de la hora son, entonces, **31.62** para \(\Theta(n^2)\) y **791** para \(\Theta(n \log n)\).

### El factor de \(n \log_2 n\) sube con \(n\)

La misma búsqueda, siempre con una máquina mil veces más rápida, y el presupuesto de la lenta recorriendo potencias de 10. El cuadrático se queda en \(\sqrt{1000}\). El otro sube hacia 1000.

| presupuesto lento | \(n\) | \(n'\) | factor |
|---:|---:|---:|---:|
| 100 | 22 | 7 740 | 351.82 |
| \(10^6\) | 62 746 | 39 620 077 | 631.44 |
| \(10^9\) | 39 620 077 | 28 781 593 877 | 726.44 |
| una hora, \(3.6 \times 10^{12}\) | 98 574 774 544 | 78 008 697 597 778 | 791.37 |
| \(10^{15}\) | 22 543 946 715 285 | 18 505 228 185 754 413 | 820.85 |

![A la izquierda, el factor contra k partiendo de una hora. A la derecha, el factor a 1000× contra el n de la máquina lenta: n² es la recta √1000 y n log₂ n sube hacia 1000.](factores_hora.png)

La curva azul de la izquierda es \(\sqrt{k}\). En \(k = 1000\) vale 31.62. La naranja es el factor de \(n \log_2 n\) para esa misma hora, y en \(k = 1000\) vale 791. La punteada es el factor del algoritmo lineal, que es \(k\). La naranja va entre las otras dos.

A la derecha el eje horizontal es el \(n\) de la máquina lenta y la máquina rápida es siempre mil veces más rápida. La azul es la horizontal \(\sqrt{1000}\). La naranja pasa por el caso de 100 operaciones, factor 351.82, y por la hora, factor 791.37, y sigue subiendo hacia 1000. Volver a ejecutar `hora.py` dibuja esta figura y reimprime las dos tablas.

`hora.html` abre en la hora y en \(k = 1000\), con estos enteros. El botón **100 operaciones** carga el caso de arriba: 10 y 316, 22 y 7 740. El control de \(k\) recorre el eje de la gráfica izquierda.

### Si los datos también crecen

La sección 7 mira el mismo presupuesto al revés: en diez años la máquina es 10 veces más rápida y los datos son 10 veces más grandes. El tiempo nuevo, partido por el de hoy, es el costo de \(10n\) dividido por 10.

Para el cuadrático eso es \(100/10 = 10\): la hora de hoy pasa a ser diez horas. El tamaño que cabe solo creció 3.16 veces, y los datos crecieron 10.

Para \(n \log_2 n\), con el \(n\) de la hora, \(\log_2 n = 36.520\) y \(\log_2(10n) = 39.842\). El cociente de los tiempos es

$$39.842 / 36.520 = 1.091.$$

La misma hora alcanza, con un 9 % de más. El factor 791 contra el factor 31.62 es esta diferencia: casi todo el hardware nuevo se convierte en tamaño cuando el costo es \(n \log n\), y casi nada cuando el costo es \(n^2\).
