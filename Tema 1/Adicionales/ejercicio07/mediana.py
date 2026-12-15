"""El n-ésimo menor de dos arreglos ordenados de largo n.

No sortea. El caso chico es A = [1, 4, 7, 10] y B = [2, 5, 8, 11].
La familia del corte i, para i de 0 a n, se arma con el valor n + i.
"""

import math

import matplotlib.pyplot as plt


A4 = [1, 4, 7, 10]
B4 = [2, 5, 8, 11]
A4_REV = [2, 5, 8, 11]
B4_REV = [1, 4, 7, 10]
A3 = [1, 3, 8]
B3 = [2, 5, 9]


def cota_algoritmo(n):
    """Comparaciones de n_esimo: techo(log2 n) + 1. Para n = 1 es 1."""
    if n <= 1:
        return 1
    return math.ceil(math.log2(n)) + 1


def cota_info(n):
    """Piso de información: techo(log2(n + 1)), los n + 1 cortes."""
    return math.ceil(math.log2(n + 1))


def n_esimo(A, B):
    """El n-ésimo menor (rango 1) de dos arreglos ordenados del mismo largo.

    Cada vuelta con k > 1 compara un elemento de cada tramo y tira
    floor(k/2) elementos de uno de los dos. La última comparación es
    el mínimo de las dos cabezas. Devuelve el valor y la traza.
    """
    if len(A) != len(B) or len(A) == 0:
        raise ValueError("los dos arreglos tienen el mismo largo n ≥ 1")
    ia = ib = 0
    na = nb = k = len(A)
    traza = []
    while k > 1:
        mitad = k // 2
        x = A[ia + mitad - 1]
        y = B[ib + mitad - 1]
        tiro = "A" if x <= y else "B"
        traza.append(_paso(A, B, ia, na, ib, nb, k, mitad, x, y, tiro))
        if x <= y:
            ia += mitad
            na -= mitad
        else:
            ib += mitad
            nb -= mitad
        k -= mitad
        if na < k or nb < k:
            raise AssertionError("un tramo quedó más corto que el rango")
    x = A[ia]
    y = B[ib]
    traza.append(_paso(A, B, ia, na, ib, nb, k, None, x, y, "min"))
    return (x if x <= y else y), traza


def _paso(A, B, ia, na, ib, nb, k, mitad, x, y, tiro):
    return {
        "A": A[ia : ia + na],
        "B": B[ib : ib + nb],
        "k": k,
        "phi": na + nb,
        "mitad": mitad,
        "x": x,
        "y": y,
        "tiro": tiro,
    }


def familia(n, i):
    """Arreglos ordenados cuyo n-ésimo es n + i, para i de 0 a n.

    Hay n - 1 enteros menores que V = n + i y n mayores. El corte i
    dice cuántos de los n menores salen de A.
    """
    v = n + i
    menores = list(range(v - (n - 1), v))
    mayores = list(range(v + 1, v + 1 + n))
    if i == 0:
        return mayores, menores + [v]
    a = menores[: i - 1] + [v] + mayores[: n - i]
    b = menores[i - 1 :] + mayores[n - i :]
    return a, b


def referencia(A, B):
    return sorted(A + B)[len(A) - 1]


def imprimir_traza(titulo, A, B):
    valor, traza = n_esimo(A, B)
    print(titulo)
    print(f"  A = {A}")
    print(f"  B = {B}")
    print(f"  {'paso':>4} {'k':>3} {'Φ':>3} {'compara':>12}  qué pasa")
    for i, p in enumerate(traza, 1):
        if p["tiro"] == "min":
            signo = "≤" if p["x"] <= p["y"] else ">"
            que = f"devuelve {valor}"
        elif p["tiro"] == "A":
            signo = "≤"
            que = f"tira {p['mitad']} de A, queda k = {p['k'] - p['mitad']}"
        else:
            signo = ">"
            que = f"tira {p['mitad']} de B, queda k = {p['k'] - p['mitad']}"
        compara = f"{p['x']} {signo} {p['y']}"
        print(f"  {i:>4} {p['k']:>3} {p['phi']:>3} {compara:>12}  {que}")
        print(f"       A vivo {p['A']}")
        print(f"       B vivo {p['B']}")
    print(f"  valor = {valor}   comparaciones = {len(traza)}")
    print()
    return valor, traza


def main():
    print("caso chico, los arreglos del texto")
    valor, traza = imprimir_traza("el 5", A4, B4)
    if valor != 5 or [p["phi"] for p in traza] != [8, 6, 5]:
        raise AssertionError((valor, traza))
    if [p["k"] for p in traza] != [4, 2, 1]:
        raise AssertionError(traza)
    if [p["tiro"] for p in traza] != ["A", "B", "min"]:
        raise AssertionError(traza)
    if traza[0]["x"] != 4 or traza[0]["y"] != 5:
        raise AssertionError(traza[0])
    if traza[1]["x"] != 7 or traza[1]["y"] != 2:
        raise AssertionError(traza[1])
    if traza[2]["x"] != 7 or traza[2]["y"] != 5:
        raise AssertionError(traza[2])

    valor_r, traza_r = imprimir_traza("el 5, al revés", A4_REV, B4_REV)
    if valor_r != 5 or [p["phi"] for p in traza_r] != [8, 6, 5]:
        raise AssertionError((valor_r, traza_r))
    if [p["tiro"] for p in traza_r] != ["B", "A", "min"]:
        raise AssertionError(traza_r)

    valor3, traza3 = imprimir_traza("n = 3, el tercero es 3", A3, B3)
    if valor3 != 3 or [p["phi"] for p in traza3] != [6, 5, 4]:
        raise AssertionError((valor3, traza3))
    if len(traza3) != 3 or cota_info(3) != 2:
        raise AssertionError("n = 3 debía costar 3 contra información 2")

    repetidos = n_esimo([1, 5, 5, 8], [5, 5, 6, 9])
    if repetidos[0] != 5 or len(repetidos[1]) != 3:
        raise AssertionError(repetidos)

    elegidos = [1, 2, 3, 4, 7, 8, 15, 16, 31, 32, 64]
    print(f"{'n':>4} {'medido':>8} {'⌈log2 n⌉+1':>12} {'⌈log2(n+1)⌉':>14}")
    for n in range(1, 65):
        medido = _medir(n)
        alto = cota_algoritmo(n)
        bajo = cota_info(n)
        if medido != alto or alto - bajo not in (0, 1):
            raise AssertionError((n, medido, alto, bajo))
        if n in elegidos:
            print(f"{n:>4} {medido:>8} {alto:>12} {bajo:>14}")
    print("n de 1 a 64: toda entrada mide ⌈log2 n⌉+1, a lo sumo uno por encima de ⌈log2(n+1)⌉")
    print()
    graficar(traza)


def _medir(n):
    """Máximo de comparaciones en una familia fija. No sortea.

    Incluye los n+1 cortes, los dos arreglos separados, el interlazado
    y el arreglo constante. Todas las entradas deben costar lo mismo.
    """
    entradas = [familia(n, i) for i in range(n + 1)]
    entradas.append((list(range(n)), list(range(n, 2 * n))))
    entradas.append((list(range(n, 2 * n)), list(range(n))))
    entradas.append((list(range(0, 2 * n, 2)), list(range(1, 2 * n, 2))))
    entradas.append(([7] * n, [7] * n))
    costos = []
    for A, B in entradas:
        if A != sorted(A) or B != sorted(B):
            raise AssertionError("la familia no quedó ordenada")
        valor, traza = n_esimo(A, B)
        if valor != referencia(A, B):
            raise AssertionError((A, B, valor))
        costos.append(len(traza))
    # los n+1 cortes devuelven n, n+1, ..., 2n
    cortes = {n_esimo(*familia(n, i))[0] for i in range(n + 1)}
    if cortes != set(range(n, 2 * n + 1)):
        raise AssertionError((n, cortes))
    if len(set(costos)) != 1:
        raise AssertionError((n, set(costos)))
    return costos[0]


def graficar(traza):
    ns = list(range(1, 33))
    medido = [_medir(n) for n in ns]
    alto = [cota_algoritmo(n) for n in ns]
    bajo = [cota_info(n) for n in ns]

    fig, ejes = plt.subplots(1, 2, figsize=(10.2, 4.3))

    ax = ejes[0]
    vueltas = list(range(1, len(traza) + 1))
    phis = [p["phi"] for p in traza]
    ax.plot(vueltas, phis, color="#2563eb", linewidth=2, marker="o")
    for v, phi in zip(vueltas, phis):
        ax.annotate(str(phi), (v, phi), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
    ax.set_xticks(vueltas)
    ax.set_ylim(0, 10)
    ax.set_xlabel("comparación, buscando el 5")
    ax.set_ylabel("elementos vivos, Φ")
    ax.set_title("El potencial baja: 8, 6, 5")
    ax.grid(True, linewidth=0.4, alpha=0.4)

    ax = ejes[1]
    ax.step(ns, alto, where="mid", color="#2563eb", linewidth=2, label="⌈log₂ n⌉+1")
    ax.step(ns, bajo, where="mid", color="#ea580c", linewidth=2, label="⌈log₂(n+1)⌉")
    ax.scatter(ns, medido, color="#2563eb", s=18, zorder=3, label="medido")
    ax.scatter([4], [3], color="#2563eb", s=42, zorder=4)
    ax.annotate("n = 4", (4, 3), textcoords="offset points", xytext=(8, 6), fontsize=8)
    ax.set_xlabel("n")
    ax.set_ylabel("comparaciones")
    ax.set_title("El medido cae sobre ⌈log₂ n⌉+1")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, linewidth=0.4, alpha=0.4)

    fig.tight_layout()
    fig.savefig("comparaciones.png", dpi=140)
    print("guardado comparaciones.png")


if __name__ == "__main__":
    main()
