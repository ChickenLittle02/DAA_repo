"""Búsqueda binaria: traza, peor caso y cota ⌈log2(n+1)⌉.

No sortea. El arreglo del caso chico es el del texto, y el peor caso
recorre, para cada n, las n claves y los n+1 huecos.
"""

import math

import matplotlib.pyplot as plt


ARREGLO = [2, 5, 8, 11, 14, 17, 20]


def buscar(A, x):
    """Devuelve el índice de x, o -1, y la traza de comparaciones de tres vías.

    El intervalo vivo es [lo, hi). Una comparación es A[mid] contra x.
    """
    lo, hi = 0, len(A)
    traza = []
    while lo < hi:
        mid = (lo + hi) // 2
        phi = hi - lo
        if A[mid] == x:
            traza.append(_paso(lo, hi, phi, mid, A[mid], "igual", lo, hi))
            return mid, traza
        if A[mid] < x:
            lo2, hi2 = mid + 1, hi
            cual = "menor"
        else:
            lo2, hi2 = lo, mid
            cual = "mayor"
        nuevo = hi2 - lo2
        if nuevo > phi // 2 or nuevo >= phi:
            raise AssertionError(f"el potencial no bajó: {phi} -> {nuevo}")
        traza.append(_paso(lo, hi, phi, mid, A[mid], cual, lo2, hi2))
        lo, hi = lo2, hi2
    return -1, traza


def _paso(lo, hi, phi, mid, valor, cual, lo2, hi2):
    return {
        "lo": lo,
        "hi": hi,
        "phi": phi,
        "abiertas": phi + 1,
        "mid": mid,
        "valor": valor,
        "cual": cual,
        "lo2": lo2,
        "hi2": hi2,
    }


def cota(n):
    return math.ceil(math.log2(n + 1))


def peor_caso(n):
    """El máximo de comparaciones sobre las n claves y los n+1 huecos."""
    A = [2 * i for i in range(n)]
    peor = 0
    for x in range(-1, 2 * n + 1):
        indice, traza = buscar(A, x)
        esperado = A.index(x) if x in set(A) else -1
        if indice != esperado:
            raise AssertionError((n, x, indice, esperado))
        peor = max(peor, len(traza))
    return peor


def traza_rota(A, x, tope):
    """La misma búsqueda con lo = mid cuando A[mid] < x. Se corta en `tope`."""
    lo, hi = 0, len(A)
    pasos = []
    for _ in range(tope):
        if lo >= hi:
            return True, pasos
        mid = (lo + hi) // 2
        phi = hi - lo
        if A[mid] == x:
            pasos.append((phi, phi, "igual"))
            return True, pasos
        if A[mid] < x:
            lo2 = mid
            hi2 = hi
        else:
            lo2, hi2 = lo, mid
        pasos.append((phi, hi2 - lo2, "menor" if A[mid] < x else "mayor"))
        lo, hi = lo2, hi2
    return False, pasos


def imprimir_traza(x):
    indice, traza = buscar(ARREGLO, x)
    print(f"buscar {x} en {ARREGLO}")
    print(f"{'vuelta':>6} {'[lo, hi)':>10} {'Φ':>3} {'abiertas':>9} {'mid':>4} {'A[mid]':>7} {'respuesta':>10} {'queda':>10}")
    for i, p in enumerate(traza, 1):
        if p["cual"] == "igual":
            queda = f"devuelve {indice}"
        else:
            queda = f"[{p['lo2']}, {p['hi2']})"
        vivo = f"[{p['lo']}, {p['hi']})"
        print(
            f"{i:>6} {vivo:>10} {p['phi']:>3} {p['abiertas']:>9} "
            f"{p['mid']:>4} {p['valor']:>7} {p['cual']:>10} {queda:>10}"
        )
    if indice == -1:
        print(f"  intervalo vacío, Φ = 0, devuelve -1")
    print(f"  comparaciones = {len(traza)}   ⌈log2({len(ARREGLO)}+1)⌉ = {cota(len(ARREGLO))}")
    print()
    return traza


def main():
    print("caso chico, el arreglo del texto")
    t14 = imprimir_traza(14)
    t12 = imprimir_traza(12)
    t11 = imprimir_traza(11)
    t21 = imprimir_traza(21)

    if [p["phi"] for p in t14] != [7, 3, 1] or [p["abiertas"] for p in t14] != [8, 4, 2]:
        raise AssertionError("la traza de 14 no es la del texto")
    if t14[-1]["cual"] != "igual" or t14[-1]["mid"] != 4:
        raise AssertionError("14 no quedó en el índice 4")
    if [p["phi"] for p in t12] != [7, 3, 1]:
        raise AssertionError("12 no comparte las dos primeras vueltas")
    if len(t11) != 1 or t11[0]["cual"] != "igual":
        raise AssertionError("11 no se resuelve en la primera comparación")
    if [p["phi"] for p in t21] != [7, 3, 1]:
        raise AssertionError(t21)

    termino, pasos = traza_rota(ARREGLO, 21, 8)
    print("la variante lo = mid, buscando 21, cortada a 8 comparaciones")
    print("  Φ antes -> Φ después:", ", ".join(f"{a}->{b}" for a, b, _ in pasos))
    print(f"  terminó: {termino}")
    print()
    if termino or pasos[-1][0] != 1 or pasos[-1][1] != 1:
        raise AssertionError("la variante debía quedarse en Φ = 1")

    elegidos = [1, 2, 3, 4, 7, 8, 15, 16, 31, 32, 64]
    print(f"{'n':>4} {'peor caso':>10} {'⌈log2(n+1)⌉':>12}")
    for n in range(1, 65):
        medido = peor_caso(n)
        if medido != cota(n):
            raise AssertionError((n, medido, cota(n)))
        if n in elegidos:
            print(f"{n:>4} {medido:>10} {cota(n):>12}")
    print("n de 1 a 64: el peor caso medido es ⌈log2(n+1)⌉")
    print()
    graficar(t14)


def graficar(t14):
    ns = list(range(1, 33))
    medido = [peor_caso(n) for n in ns]
    teoria = [cota(n) for n in ns]

    fig, ejes = plt.subplots(1, 2, figsize=(10.2, 4.3))

    ax = ejes[0]
    vueltas = list(range(1, len(t14) + 1))
    phis = [p["phi"] for p in t14]
    ax.plot(vueltas, phis, color="#2563eb", linewidth=2, marker="o")
    for v, phi in zip(vueltas, phis):
        ax.annotate(str(phi), (v, phi), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
    ax.set_xticks(vueltas)
    ax.set_ylim(0, 8)
    ax.set_xlabel("comparación, buscando 14")
    ax.set_ylabel("largo del intervalo, Φ")
    ax.set_title("El potencial baja: 7, 3, 1")
    ax.grid(True, linewidth=0.4, alpha=0.4)

    ax = ejes[1]
    ax.step(ns, teoria, where="mid", color="#ea580c", linewidth=2, label="⌈log₂(n+1)⌉")
    ax.scatter(ns, medido, color="#2563eb", s=18, zorder=3, label="peor caso medido")
    ax.scatter([7], [3], color="#2563eb", s=42, zorder=4)
    ax.annotate("n = 7", (7, 3), textcoords="offset points", xytext=(8, -12), fontsize=8)
    ax.set_xlabel("n")
    ax.set_ylabel("comparaciones")
    ax.set_title("El peor caso cae sobre la cota")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, linewidth=0.4, alpha=0.4)

    fig.tight_layout()
    fig.savefig("comparaciones.png", dpi=140)
    print("guardado comparaciones.png")


if __name__ == "__main__":
    main()
