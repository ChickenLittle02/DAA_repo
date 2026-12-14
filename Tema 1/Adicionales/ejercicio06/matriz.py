"""Matriz con filas y columnas no decrecientes: traza y peor caso 2n-1.

No sortea. La matriz del caso chico es D(4), y el peor caso recorre,
para cada n, todas las claves entre el mínimo y el máximo de D(n).
"""

import matplotlib.pyplot as plt


def matriz(n):
    """D(n): 2(i+j) en i+j <= n-1, y 2(i+j)+2 en i+j >= n.

    El valor 2n-1 no aparece. Cada casilla de la banda i+j in {n-1, n}
    se puede subir o bajar a 2n-1 y la matriz sigue ordenada.
    """
    A = []
    for i in range(n):
        fila = []
        for j in range(n):
            s = i + j
            fila.append(2 * s if s <= n - 1 else 2 * s + 2)
        A.append(fila)
    return A


def ordenada(A):
    n = len(A)
    for i in range(n):
        for j in range(n):
            if j + 1 < n and A[i][j] > A[i][j + 1]:
                return False
            if i + 1 < n and A[i][j] > A[i + 1][j]:
                return False
    return True


def banda(n):
    """Las 2n-1 casillas con i+j = n-1 o i+j = n, en el orden del recorrido."""
    celdas = [(0, n - 1)]
    for i in range(1, n):
        celdas.append((i, n - i))
        celdas.append((i, n - 1 - i))
    return celdas


def contiene(A, x):
    """True si x está. Cada comparación es la casilla viva contra x.

    Se entra por la esquina (0, n-1). Φ es filas vivas más columnas vivas.
    """
    n = len(A)
    i, j = 0, n - 1
    traza = []
    while i < n and j >= 0:
        filas, columnas = n - i, j + 1
        phi = filas + columnas
        valor = A[i][j]
        if valor == x:
            traza.append(_paso(i, j, valor, filas, columnas, phi, "igual", i, j))
            return True, traza
        if valor > x:
            i2, j2 = i, j - 1
            cual = "mayor"
        else:
            i2, j2 = i + 1, j
            cual = "menor"
        traza.append(_paso(i, j, valor, filas, columnas, phi, cual, i2, j2))
        if (n - i2) + (j2 + 1) != phi - 1:
            raise AssertionError(f"el potencial no bajó en 1: {phi}")
        i, j = i2, j2
    return False, traza


def _paso(i, j, valor, filas, columnas, phi, cual, i2, j2):
    return {
        "i": i,
        "j": j,
        "valor": valor,
        "filas": filas,
        "columnas": columnas,
        "phi": phi,
        "cual": cual,
        "i2": i2,
        "j2": j2,
    }


def esta(A, x):
    return any(valor == x for fila in A for valor in fila)


def peor_caso(n):
    """El máximo de comparaciones entre el mínimo de D(n) y el máximo, inclusive."""
    A = matriz(n)
    peor = 0
    for x in range(A[0][0] - 1, A[n - 1][n - 1] + 2):
        hallado, traza = contiene(A, x)
        if hallado != esta(A, x):
            raise AssertionError((n, x, hallado))
        if len(traza) > 2 * n - 1:
            raise AssertionError((n, x, len(traza)))
        peor = max(peor, len(traza))
    return peor


def imprimir(A, x):
    hallado, traza = contiene(A, x)
    print(f"buscar {x}")
    print(f"{'paso':>4} {'celda':>8} {'valor':>6} {'filas':>6} {'cols':>6} {'Φ':>3} {'qué pasa'}")
    for k, p in enumerate(traza, 1):
        if p["cual"] == "igual":
            queda = f"{p['valor']} = {x}, está"
        elif p["cual"] == "mayor":
            queda = f"{p['valor']} > {x}, tira la columna {p['j']}"
        else:
            queda = f"{p['valor']} < {x}, tira la fila {p['i']}"
        celda = f"({p['i']}, {p['j']})"
        print(
            f"{k:>4} {celda:>8} {p['valor']:>6} {p['filas']:>6} "
            f"{p['columnas']:>6} {p['phi']:>3} {queda}"
        )
    if not hallado:
        print("  subrectángulo vacío, devuelve que no está")
    print(f"  comparaciones = {len(traza)}   2n-1 = {2 * len(A) - 1}")
    print()
    return hallado, traza


def main():
    print("matriz del texto, n = 4")
    A = matriz(4)
    for fila in A:
        print(" ", fila)
    print()
    if A != [
        [0, 2, 4, 6],
        [2, 4, 6, 10],
        [4, 6, 10, 12],
        [6, 10, 12, 14],
    ]:
        raise AssertionError(A)

    hay7, t7 = imprimir(A, 7)
    hay4, t4 = imprimir(A, 4)

    celdas7 = [(p["i"], p["j"]) for p in t7]
    if hay7 or celdas7 != banda(4) or [p["phi"] for p in t7] != [8, 7, 6, 5, 4, 3, 2]:
        raise AssertionError(t7)
    if not hay4 or len(t4) != 2 or t4[-1]["cual"] != "igual" or (t4[-1]["i"], t4[-1]["j"]) != (0, 2):
        raise AssertionError(t4)

    cambiada = [fila[:] for fila in A]
    cambiada[3][0] = 7
    if not ordenada(cambiada):
        raise AssertionError("la matriz con (3, 0) = 7 dejó de estar ordenada")
    hay, t_cambiada = contiene(cambiada, 7)
    if not hay or [(p["i"], p["j"], p["valor"]) for p in t_cambiada[:6]] != [
        (p["i"], p["j"], p["valor"]) for p in t7[:6]
    ]:
        raise AssertionError("las seis primeras comparaciones cambiaron")
    if t_cambiada[6]["cual"] != "igual" or t_cambiada[6]["valor"] != 7:
        raise AssertionError(t_cambiada[6])
    print("con (3, 0) = 7, las seis primeras comparaciones coinciden y la séptima encuentra el 7")
    print()

    elegidos = [1, 2, 3, 4, 8, 16, 32, 64]
    print(f"{'n':>4} {'peor caso':>10} {'2n-1':>6}")
    for n in range(1, 65):
        D = matriz(n)
        x = 2 * n - 1
        if not ordenada(D) or esta(D, x):
            raise AssertionError("D no sirve de matriz del adversario")
        if len(banda(n)) != 2 * n - 1:
            raise AssertionError(len(banda(n)))
        hallado, traza = contiene(D, x)
        if hallado or [(p["i"], p["j"]) for p in traza] != banda(n):
            raise AssertionError((n, hallado, traza))
        for i, j in banda(n):
            C = [fila[:] for fila in D]
            C[i][j] = x
            if not ordenada(C) or not esta(C, x):
                raise AssertionError((n, i, j))
            otros = sum(valor == x for fila in C for valor in fila)
            if otros != 1:
                raise AssertionError((n, i, j, otros))
            encontro, _ = contiene(C, x)
            if not encontro:
                raise AssertionError((n, i, j))
        medido = peor_caso(n)
        if medido != 2 * n - 1:
            raise AssertionError((n, medido))
        if n in elegidos:
            print(f"{n:>4} {medido:>10} {2 * n - 1:>6}")
    print("n de 1 a 64: el peor caso medido es 2n-1")
    print()
    graficar(t7)


def graficar(t7):
    ns = list(range(1, 33))
    medido = [peor_caso(n) for n in ns]
    teoria = [2 * n - 1 for n in ns]

    fig, ejes = plt.subplots(1, 2, figsize=(10.2, 4.3))

    ax = ejes[0]
    pasos = list(range(1, len(t7) + 1))
    phis = [p["phi"] for p in t7]
    ax.plot(pasos, phis, color="#2563eb", linewidth=2, marker="o")
    for paso, phi in zip(pasos, phis):
        ax.annotate(str(phi), (paso, phi), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
    ax.set_xticks(pasos)
    ax.set_ylim(0, 9)
    ax.set_xlabel("comparación, buscando 7")
    ax.set_ylabel("filas vivas + columnas vivas, Φ")
    ax.set_title("El potencial baja de uno en uno")
    ax.grid(True, linewidth=0.4, alpha=0.4)

    ax = ejes[1]
    ax.plot(ns, teoria, color="#ea580c", linewidth=2, label="2n − 1")
    ax.scatter(ns, medido, color="#2563eb", s=18, zorder=3, label="peor caso medido")
    ax.scatter([4], [7], color="#2563eb", s=42, zorder=4)
    ax.annotate("n = 4", (4, 7), textcoords="offset points", xytext=(8, -12), fontsize=8)
    ax.set_xlabel("n")
    ax.set_ylabel("comparaciones")
    ax.set_title("El peor caso cae sobre 2n − 1")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, linewidth=0.4, alpha=0.4)

    fig.tight_layout()
    fig.savefig("comparaciones.png", dpi=140)
    print("guardado comparaciones.png")


if __name__ == "__main__":
    main()
