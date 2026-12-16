"""Mezcla que deja de comparar cuando a A le queda un elemento.

El caso chico no sortea: A = [1, 3, 6, 7] y B = [2, 4, 5, 8].
La enumeración de las C(2n, n) entradas, para n de 1 a 8, tampoco sortea.
Las pruebas al azar usan random.Random(20261109) en la mezcla y
random.Random(11) en el torneo de la sección 8.
"""

import math
import random
from itertools import combinations

import matplotlib.pyplot as plt


A4 = [1, 3, 6, 7]
B4 = [2, 4, 5, 8]
A4_CORRECTO = [1, 2, 8, 9]
B4_CORRECTO = [3, 4, 5, 6]
A4_INTER = [0, 2, 4, 6]
B4_INTER = [1, 3, 5, 7]


def mezcla(A, B):
    """Mezcla con el atajo. Devuelve la salida, la traza y el cierre.

    El ciclo compara mientras a A le quede más de un elemento y a B le
    quede alguno. Si B se acaba, vuelca el resto de A. Si no, vuelca el
    resto de B y después el último de A, sin compararlo.
    """
    if len(A) != len(B) or len(A) == 0:
        raise ValueError("las dos listas tienen el mismo largo n ≥ 1")
    n = len(A)
    R = []
    i = j = 0
    traza = []
    while i < n - 1 and j < n:
        phi = (n - 1 - i) + (n - j)
        sale_a = A[i] <= B[j]
        traza.append(
            {
                "i": i,
                "j": j,
                "phi": phi,
                "x": A[i],
                "y": B[j],
                "sale": "A" if sale_a else "B",
                "valor": A[i] if sale_a else B[j],
            }
        )
        if sale_a:
            R.append(A[i])
            i += 1
        else:
            R.append(B[j])
            j += 1
    phi_final = (n - 1 - i) + (n - j)
    if j == n:
        resto = list(A[i:])
        R.extend(resto)
        cierre = {"tipo": "A", "resto": resto, "ultimo": None, "i": i, "j": j, "phi": phi_final}
    else:
        resto = list(B[j:])
        R.extend(resto)
        R.append(A[i])
        cierre = {"tipo": "B", "resto": resto, "ultimo": A[i], "i": i, "j": j, "phi": phi_final}
    return R, traza, cierre


def peor_que_falla(n):
    """Entrada de largo n que hace 2n-2 comparaciones y se equivoca.

    El último de A queda estrictamente entre el penúltimo de B y el último.
    """
    if n == 1:
        return [1], [2]
    A = [2 * i + 1 for i in range(n - 2)] + [2 * n - 2, 2 * n - 1]
    B = [2 * i + 2 for i in range(n - 2)] + [2 * n - 3, 2 * n]
    return A, B


def peor_correcto(n):
    """Entrada de largo n que hace 2n-2 comparaciones y acierta.

    B se acaba cuando a A todavía le quedan dos elementos.
    """
    if n == 1:
        return [2], [1]
    A = list(range(1, n - 1)) + [2 * n, 2 * n + 1]
    B = list(range(n - 1, 2 * n - 1))
    return A, B


def intercalada(n):
    """La cadena de la sección 6: a1 < b1 < ... < an < bn."""
    return list(range(0, 2 * n, 2)), list(range(1, 2 * n, 2))


def referencia(A, B):
    return sorted(A + B)


def enumerar(n):
    """Recorre las C(2n, n) formas de repartir 0..2n-1 en dos listas ordenadas."""
    total = fallos = peor = 0
    for comb in combinations(range(2 * n), n):
        A = list(comb)
        elegido = set(comb)
        B = [v for v in range(2 * n) if v not in elegido]
        R, traza, _ = mezcla(A, B)
        peor = max(peor, len(traza))
        total += 1
        mal = R != referencia(A, B)
        if mal != (A[-1] < B[-1]):
            raise AssertionError((A, B, R, mal))
        fallos += mal
    return total, fallos, peor


def torneo(A, saltar_primera=False):
    """Segundo mayor. Con saltar_primera se omite el rival de la primera ronda."""
    jugadores = [(x, []) for x in A]
    while len(jugadores) > 1:
        ronda = []
        for i in range(0, len(jugadores) - 1, 2):
            (a, va), (b, vb) = jugadores[i], jugadores[i + 1]
            ronda.append((a, va + [b]) if a > b else (b, vb + [a]))
        if len(jugadores) % 2:
            ronda.append(jugadores[-1])
        jugadores = ronda
    _maximo, vencidos = jugadores[0]
    candidatos = vencidos[1:] if saltar_primera else vencidos
    segundo = candidatos[0]
    for c in candidatos[1:]:
        if c > segundo:
            segundo = c
    return segundo


def imprimir_traza(titulo, A, B):
    R, traza, cierre = mezcla(A, B)
    print(titulo)
    print(f"  A = {A}")
    print(f"  B = {B}")
    print(f"  {'paso':>4} {'i':>2} {'j':>2} {'Φ':>2} {'compara':>8}  sale")
    for k, p in enumerate(traza, 1):
        signo = "≤" if p["sale"] == "A" else ">"
        print(f"  {k:>4} {p['i']:>2} {p['j']:>2} {p['phi']:>2} {p['x']:>3} {signo} {p['y']:<2}  {p['valor']}")
    print(f"  cierre {cierre['tipo']} resto {cierre['resto']} ultimo {cierre['ultimo']} Φ {cierre['phi']}")
    print(f"  salida {R}")
    print(f"  mezcla {referencia(A, B)}")
    print(f"  comparaciones {len(traza)}")
    print()
    return R, traza, cierre


def main():
    print("caso chico")
    R, traza, cierre = imprimir_traza("peor caso que falla", A4, B4)
    if R != [1, 2, 3, 4, 5, 6, 8, 7]:
        raise AssertionError(R)
    if [p["phi"] for p in traza] != [7, 6, 5, 4, 3, 2]:
        raise AssertionError(traza)
    if [p["sale"] for p in traza] != ["A", "B", "A", "B", "B", "A"]:
        raise AssertionError(traza)
    if [p["valor"] for p in traza] != [1, 2, 3, 4, 5, 6]:
        raise AssertionError(traza)
    if cierre["phi"] != 1 or cierre["tipo"] != "B" or cierre["resto"] != [8] or cierre["ultimo"] != 7:
        raise AssertionError(cierre)
    if len(traza) != 2 * 4 - 2:
        raise AssertionError(len(traza))

    Rc, trazac, cierrec = imprimir_traza("peor caso que acierta", A4_CORRECTO, B4_CORRECTO)
    if Rc != referencia(A4_CORRECTO, B4_CORRECTO) or len(trazac) != 6 or cierrec["tipo"] != "A":
        raise AssertionError((Rc, cierrec))
    if cierrec["phi"] != 1 or cierrec["resto"] != [8, 9]:
        raise AssertionError(cierrec)

    Ri, trazai, cierrei = imprimir_traza("intercalada de la sección 6", A4_INTER, B4_INTER)
    if Ri != [0, 1, 2, 3, 4, 5, 7, 6] or len(trazai) != 5 or cierrei["ultimo"] != 6:
        raise AssertionError((Ri, len(trazai), cierrei))

    print(f"{'n':>4} {'peor':>6} {'2n-2':>6} {'2n-1':>6} {'fallos':>8} {'C(2n,n)':>10}")
    filas = {}
    for n in range(1, 9):
        total, fallos, peor = enumerar(n)
        if peor != 2 * n - 2 or fallos * 2 != total:
            raise AssertionError((n, peor, fallos, total))
        binom = math.comb(2 * n, n)
        if total != binom:
            raise AssertionError((n, total, binom))
        A, B = peor_que_falla(n)
        Rf, trf, _ = mezcla(A, B)
        if len(trf) != 2 * n - 2 or Rf == referencia(A, B) or not (A[-1] < B[-1]):
            raise AssertionError((n, A, B, Rf, len(trf)))
        Ac, Bc = peor_correcto(n)
        Rc, trc, _ = mezcla(Ac, Bc)
        if len(trc) != 2 * n - 2 or Rc != referencia(Ac, Bc):
            raise AssertionError((n, Ac, Bc, Rc, len(trc)))
        Ai, Bi = intercalada(n)
        _Ri, tri, _ = mezcla(Ai, Bi)
        esperado = 0 if n == 1 else 2 * n - 3
        if len(tri) != esperado or Ai[-1] >= Bi[-1]:
            raise AssertionError((n, len(tri), esperado))
        filas[n] = (peor, fallos, total)
        print(f"{n:>4} {peor:>6} {2 * n - 2:>6} {2 * n - 1:>6} {fallos:>8} {total:>10}")
    print("n de 1 a 8: el máximo es 2n-2 y los fallos son la mitad de C(2n, n)")
    print()

    rng_m = random.Random(20261109)
    rng_t = random.Random(11)
    planes = [(8, 20_000), (16, 20_000), (64, 20_000), (256, 20_000), (1024, 20_000)]
    print(f"{'n':>6} {'pruebas':>8} {'mezcla':>10} {'torneo':>10} {'1/(n-1)':>10}")
    medicion = []
    for n, pruebas in planes:
        fallos_m = 0
        for _ in range(pruebas):
            elegidos = rng_m.sample(range(2 * n), n)
            A = sorted(elegidos)
            elegido = set(elegidos)
            B = [v for v in range(2 * n) if v not in elegido]
            R, _, _ = mezcla(A, B)
            fallos_m += R != referencia(A, B)
        fallos_t = 0
        for _ in range(pruebas):
            A = rng_t.sample(range(10 * n), n)
            fallos_t += torneo(A, saltar_primera=True) != sorted(A)[-2]
        pm = 100 * fallos_m / pruebas
        pt = 100 * fallos_t / pruebas
        cota = 100 / (n - 1)
        medicion.append((n, pruebas, pm, pt, cota))
        print(f"{n:>6} {pruebas:>8} {pm:>9.2f}% {pt:>9.2f}% {cota:>9.2f}%")
    print("semillas: mezcla random.Random(20261109), torneo random.Random(11)")
    print()
    graficar(traza, medicion)


def graficar(traza, medicion):
    fig, ejes = plt.subplots(1, 2, figsize=(10.2, 4.3))

    ax = ejes[0]
    phis = [p["phi"] for p in traza] + [1]
    xs = list(range(0, len(phis)))
    ax.plot(xs, phis, color="#2563eb", linewidth=2, marker="o")
    for x, phi in zip(xs, phis):
        ax.annotate(str(phi), (x, phi), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
    ax.set_xticks(xs)
    ax.set_ylim(0, 9)
    ax.set_xlabel("comparaciones hechas, n = 4")
    ax.set_ylabel("Φ")
    ax.set_title("Φ baja de 7 a 1")
    ax.grid(True, linewidth=0.4, alpha=0.4)

    ax = ejes[1]
    ns = list(range(1, 33))
    medido = []
    for n in ns:
        if n <= 8:
            _total, _fallos, peor = enumerar(n)
        else:
            A, B = peor_que_falla(n)
            _R, tr, _ = mezcla(A, B)
            peor = len(tr)
            if peor != 2 * n - 2:
                raise AssertionError((n, peor))
        medido.append(peor)
    cota = [2 * n - 1 for n in ns]
    ax.plot(ns, cota, color="#ea580c", linewidth=2, label="2n − 1")
    ax.plot(ns, medido, color="#2563eb", linewidth=2, label="peor caso medido")
    ax.scatter([4], [6], color="#2563eb", s=42, zorder=4)
    ax.annotate("n = 4", (4, 6), textcoords="offset points", xytext=(8, -12), fontsize=8)
    ax.set_xlabel("n")
    ax.set_ylabel("comparaciones")
    ax.set_title("El medido queda en 2n − 2")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, linewidth=0.4, alpha=0.4)

    fig.tight_layout()
    fig.savefig("comparaciones.png", dpi=140)
    print("guardado comparaciones.png")

    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ns = [t[0] for t in medicion]
    ax.plot(ns, [t[2] for t in medicion], color="#2563eb", linewidth=2, marker="o", label="mezcla")
    ax.plot(ns, [t[3] for t in medicion], color="#ea580c", linewidth=2, marker="o", label="torneo con atajo")
    ax.plot(ns, [t[4] for t in medicion], color="#ea580c", linewidth=1, linestyle="--", label="1/(n − 1)")
    ax.set_xscale("log", base=2)
    ax.set_xticks(ns)
    ax.set_xticklabels([str(n) for n in ns])
    ax.set_ylim(0, 60)
    ax.set_xlabel("n")
    ax.set_ylabel("porcentaje de fallos")
    ax.set_title("La mezcla se queda en la mitad")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, linewidth=0.4, alpha=0.4)
    fig.tight_layout()
    fig.savefig("fallos.png", dpi=140)
    print("guardado fallos.png")


if __name__ == "__main__":
    main()
