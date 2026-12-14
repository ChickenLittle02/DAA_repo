"""Floyd: traza de las dos listas del texto y vueltas contra el largo.

No sortea. La lista con ciclo es 1→2→3→4→5→2. La otra es 1→2→3→4→5.
"""

import math

import matplotlib.pyplot as plt


def cadena(n):
    sig = {i: i + 1 for i in range(1, n)}
    sig[n] = None
    return sig


def rho(mu, lam):
    """Cola de mu nodos y ciclo de lam. Los nodos son 1..mu+lam."""
    n = mu + lam
    sig = {i: i + 1 for i in range(1, n)}
    entrada = 1 if mu == 0 else mu + 1
    sig[n] = entrada
    return sig


def hasta_null(sig, nodo):
    """Lecturas de siguiente desde nodo hasta salir de la lista."""
    if nodo is None:
        return 0
    cuenta = 0
    p = nodo
    while p is not None:
        p = sig[p]
        cuenta += 1
    return cuenta


def correr(sig, inicio=1):
    lecturas = 0

    def leer(p):
        nonlocal lecturas
        lecturas += 1
        return sig[p]

    lento = rapido = inicio
    traza = [{"vuelta": 0, "lento": lento, "rapido": rapido}]
    while rapido is not None:
        nxt = leer(rapido)
        if nxt is None:
            break
        lento = leer(lento)
        rapido = leer(nxt)
        traza.append({"vuelta": len(traza), "lento": lento, "rapido": rapido})
        if lento is not None and lento == rapido:
            return True, traza, lecturas
    return False, traza, lecturas


def encuentro(mu, lam):
    """Primera vuelta t > 0 con t >= mu y t múltiplo de lam."""
    if mu == 0:
        return lam
    return lam * math.ceil(mu / lam)


def caminar(sig, inicio, k):
    p = inicio
    for _ in range(k):
        p = sig[p]
    return p


def imprimir(titulo, sig, con_ciclo, mu=None, lam=None):
    hay, traza, lecturas = correr(sig)
    print(titulo)
    print(f"{'vuelta':>6} {'lento':>6} {'rápido':>7} {'adelanto':>9} {'Φ':>4}")
    t_star = encuentro(mu, lam) if con_ciclo else None
    for p in traza:
        t = p["vuelta"]
        if con_ciclo:
            phi = t_star - t
            adelanto = t
        else:
            phi = hasta_null(sig, p["rapido"])
            adelanto = ""
        rapido = "—" if p["rapido"] is None else p["rapido"]
        print(f"{t:>6} {p['lento']:>6} {rapido:>7} {adelanto:>9} {phi:>4}")
        if caminar(sig, 1, t) != p["lento"] or caminar(sig, 1, 2 * t) != p["rapido"]:
            raise AssertionError("el puntero no está a t y 2t del inicio")
    print(f"  hay ciclo: {hay}   vueltas: {traza[-1]['vuelta']}   lecturas: {lecturas}")
    print()
    return hay, traza, lecturas


def main():
    print("listas del texto")
    hay, ciclo, lect_c = imprimir("con ciclo  1→2→3→4→5→2", rho(1, 4), True, 1, 4)
    hay_no, cadena5, lect_s = imprimir("sin ciclo  1→2→3→4→5", cadena(5), False)

    if not hay or [ (p["lento"], p["rapido"]) for p in ciclo ] != [
        (1, 1), (2, 3), (3, 5), (4, 3), (5, 5)
    ]:
        raise AssertionError(ciclo)
    if hay_no or [ (p["lento"], p["rapido"]) for p in cadena5 ] != [
        (1, 1), (2, 3), (3, 5)
    ]:
        raise AssertionError(cadena5)
    if [4 - p["vuelta"] for p in ciclo] != [4, 3, 2, 1, 0]:
        raise AssertionError("Φ del ciclo")
    if [hasta_null(cadena(5), p["rapido"]) for p in cadena5] != [5, 3, 1]:
        raise AssertionError("Φ de la cadena")
    if lect_c != 12 or lect_s != 7:
        raise AssertionError((lect_c, lect_s))

    elegidos = [1, 2, 3, 4, 5, 8, 16, 32, 64]
    print(f"{'n':>4} {'sin ciclo':>10} {'ciclo puro':>11} {'lecturas puras':>15}")
    for n in range(1, 65):
        hay_c, tr_c, lec_c = correr(cadena(n))
        hay_p, tr_p, lec_p = correr(rho(0, n))
        vueltas_c = tr_c[-1]["vuelta"]
        vueltas_p = tr_p[-1]["vuelta"]
        if hay_c or vueltas_c != n // 2:
            raise AssertionError(("cadena", n, hay_c, vueltas_c))
        if not hay_p or vueltas_p != n or lec_p != 3 * n:
            raise AssertionError(("puro", n, hay_p, vueltas_p, lec_p))
        for mu in range(0, n):
            lam = n - mu
            hay_r, tr_r, _ = correr(rho(mu, lam))
            t = tr_r[-1]["vuelta"]
            if not hay_r or t != encuentro(mu, lam) or t > n:
                raise AssertionError((n, mu, lam, hay_r, t, encuentro(mu, lam)))
        if n in elegidos:
            print(f"{n:>4} {vueltas_c:>10} {vueltas_p:>11} {lec_p:>15}")
    print("n de 1 a 64: sin ciclo son ⌊n/2⌋ vueltas; el ciclo puro son n, y 3n lecturas")
    print()
    graficar()


def graficar():
    ns = list(range(1, 33))
    sin = []
    puro = []
    for n in ns:
        _, tr_c, _ = correr(cadena(n))
        _, tr_p, _ = correr(rho(0, n))
        sin.append(tr_c[-1]["vuelta"])
        puro.append(tr_p[-1]["vuelta"])

    fig, ejes = plt.subplots(1, 2, figsize=(10.2, 4.3))

    ax = ejes[0]
    ax.plot([0, 1, 2, 3, 4], [4, 3, 2, 1, 0], color="#2563eb", linewidth=2, marker="o", label="con ciclo, hasta el lento")
    ax.plot([0, 1, 2], [5, 3, 1], color="#ea580c", linewidth=2, marker="o", label="sin ciclo, hasta el final")
    ax.set_xlabel("vuelta")
    ax.set_ylabel("Φ")
    ax.set_title("El potencial baja en las dos listas")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, linewidth=0.4, alpha=0.4)

    ax = ejes[1]
    ax.plot(ns, ns, color="#2563eb", linewidth=2, label="ciclo puro, n")
    ax.scatter(ns, puro, color="#2563eb", s=18, zorder=3)
    ax.plot(ns, [n // 2 for n in ns], color="#ea580c", linewidth=2, label="sin ciclo, ⌊n/2⌋")
    ax.scatter(ns, sin, color="#ea580c", s=18, zorder=3)
    ax.set_xlabel("n, nodos")
    ax.set_ylabel("vueltas")
    ax.set_title("El costo es lineal en el largo")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, linewidth=0.4, alpha=0.4)

    fig.tight_layout()
    fig.savefig("pasos.png", dpi=140)
    print("guardado pasos.png")


if __name__ == "__main__":
    main()
