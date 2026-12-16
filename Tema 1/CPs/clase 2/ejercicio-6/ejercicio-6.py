import random


def dist2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def par_mas_cercano(P, semilla=0, barajar=True):
    """El algoritmo de la sección 9. Devuelve (distancia al cuadrado, reconstrucciones)."""
    pts = list(P)
    if barajar:
        random.Random(semilla).shuffle(pts)
    d2 = dist2(pts[0], pts[1])
    lado = d2 ** 0.5 / 2

    def celda(q):
        return (int(q[0] // lado), int(q[1] // lado))

    rejilla = {celda(q): q for q in pts[:2]}
    cuenta = 0
    for i in range(2, len(pts)):
        p = pts[i]
        antes = d2
        cx, cy = celda(p)
        for dx in (-2, -1, 0, 1, 2):
            for dy in (-2, -1, 0, 1, 2):
                q = rejilla.get((cx + dx, cy + dy))
                if q is not None and dist2(p, q) < d2:
                    d2 = dist2(p, q)
        if d2 < antes:
            lado = d2 ** 0.5 / 2
            rejilla = {celda(q): q for q in pts[: i + 1]}
            cuenta += 1
        else:
            rejilla[(cx, cy)] = p
        if len(rejilla) != i + 1:
            raise RuntimeError("dos puntos cayeron en la misma celda")
    return d2, cuenta


def armonico(n):
    h = 0.0
    for k in range(n, 0, -1):
        h += 1.0 / k
    return h


def puntos_uniformes(n, semilla):
    rng = random.Random(semilla)
    return [(rng.random(), rng.random()) for _ in range(n)]


def medir(n, repeticiones=30):
    con = []
    sin = []
    for s in range(repeticiones):
        P = puntos_uniformes(n, semilla=s)
        sin.append(par_mas_cercano(P, barajar=False)[1])
        con.append(par_mas_cercano(P, semilla=1_000 + s, barajar=True)[1])
    return sum(con) / len(con), sum(sin) / len(sin)


if __name__ == "__main__":
    print(f"{'n':>8} {'con permutacion':>16} {'sin permutacion':>16} {'2H_n - 3':>10}")
    for n in (1_000, 10_000, 100_000):
        con, sin = medir(n)
        cota = 2 * armonico(n) - 3
        print(f"{n:>8} {con:>16.2f} {sin:>16.2f} {cota:>10.2f}", flush=True)
