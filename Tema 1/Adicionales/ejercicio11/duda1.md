Tienes dos dudas muy buenas y concretas insertadas en el texto del ejercicio. Vamos a resolver ambas de forma directa y visual.

---

### Duda 1 (sobre P4): ¿Cuándo y por qué $W$ está acotado por un polinomio en $n$?

**¿Por qué y cuándo sucede?**
Sucede cuando **el problema práctico limita físicamente la capacidad $W$** (por ejemplo, una mochila de senderismo que solo soporta kilos enteros, o un camión con un límite fijo pequeño), mientras que **tienes muchísimos objetos ($n$ grande) para elegir**.

Como el número $W$ no crece descontroladamente (por ejemplo, $W$ es siempre menor o igual a $100 \cdot n$), escribir $W$ en binario requiere muy pocos bits ($\log_2(100n)$), haciendo que la tabla de programación dinámica sea manejable.

**Ejemplo visual de entrada:**
Imagina que tienes **$n = 10$ objetos** y una mochila con capacidad **$W = 20\text{ kg}$** (aquí $W = 2n$, una relación lineal/polinomial con $n$).

```text
Entrada:
n = 10 objetos
W = 20  ---> En binario: 10100 (solo ocupa 5 bits)

Tabla DP a construir: (n + 1) filas × (W + 1) columnas = 11 × 21 = 231 celdas.

```

* **¿Por qué aquí es rápido (polinomial)?** Porque aunque el algoritmo hace $n \cdot W$ operaciones ($10 \times 20 = 200$), el valor numérico $W = 20$ es muy cercano a $n = 10$. Si duplicas los objetos a $n = 20$ y duplicas la capacidad a $W = 40$, las operaciones pasan de $200$ a $800$ (crecimiento cuadrático, $O(n^2)$, totalmente polinomial).
* **¿Cuándo se rompe esta ilusión?** Si mantienes $n = 10$ objetos, pero te dan una capacidad gigante como **$W = 1\,000\,000\,000$** ($10^9$). Escribir ese $W$ en la entrada apenas ocupa **30 bits** (`111011100110101100101000000000`), pero tu tabla DP ahora necesita **$10 \times 10^9$ celdas** (explota en memoria y tiempo aunque el archivo de entrada sea diminuto).

---

### Duda 2 (sobre la Solución): ¿Quiénes son $v_1, \dots, v_n$ y cómo se ven en un ejemplo?

En el problema de la mochila cada objeto tiene **dos propiedades distintas**:

1. **$w_i$ (weight / peso):** Cuánto espacio o peso consume el objeto (lo que te limita).
2. **$v_i$ (value / valor):** Qué tan importante, útil o caro es el objeto (lo que quieres maximizar).

**Ejemplo sencillo:**
Imagina que eres un ladrón (o un excursionista) con una mochila que aguanta máximo **$W = 5\text{ kg}$**, y tienes frente a ti **$n = 3$ objetos**:

| Objeto ($i$) | Qué es | Peso ($w_i$) | Valor ($v_i$) |
| --- | --- | --- | --- |
| **Objeto 1** | Lingote de hierro | $w_1 = 4\text{ kg}$ | $v_1 = \$10$ |
| **Objeto 2** | Reloj de oro | $w_2 = 2\text{ kg}$ | $v_2 = \$20$ |
| **Objeto 3** | Collar de diamantes | $w_3 = 3\text{ kg}$ | $v_3 = \$25$ |

**¿Qué hace el algoritmo con estos datos?**

* Si metes el **Objeto 1** ($4\text{ kg}$), casi llenas la mochila y solo ganas **$v_1 = \$10$**.
* Si metes el **Objeto 2 + Objeto 3**, suman $w_2 + w_3 = 2 + 3 = 5\text{ kg}$ (no pasas el límite $W = 5$), y obtienes una ganancia total de **$v_2 + v_3 = \$20 + \$25 = \$45$**.

En resumen: los **$w_i$** son el "costo" de meter cada cosa en la mochila (se comparan contra $W$), y los **$v_i$** son la "recompensa" o utilidad que buscas hacer lo más grande posible.