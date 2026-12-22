"""Verificador de estabilidad en O(n^2) y prueba del error plantado."""

import random
from collections import deque


def invertir(listas):
    n = len(listas)
    rango = [[0] * n for _ in range(n)]
    for i, lista in enumerate(listas):
        for lugar, x in enumerate(lista):
            rango[i][x] = lugar
    return rango


def gale_shapley(pref_a, pref_b, error=False):
    n = len(pref_a)
    if error:
        # Error plantado: copia la lista, sin invertirla.
        rango = [list(pref_b[b]) for b in range(n)]
    else:
        rango = invertir(pref_b)
    siguiente = [0] * n
    pareja_de_b = [None] * n
    libres = deque(range(n))

    while libres:
        a = libres.popleft()
        b = pref_a[a][siguiente[a]]
        siguiente[a] += 1
        actual = pareja_de_b[b]
        if actual is None:
            pareja_de_b[b] = a
        elif rango[b][a] < rango[b][actual]:
            pareja_de_b[b] = a
            libres.append(actual)
        else:
            libres.append(a)

    M = [None] * n
    for b, a in enumerate(pareja_de_b):
        M[a] = b
    return M


def pares_bloqueantes(M, pref_a, pref_b):
    pareja_de_b = {b: a for a, b in enumerate(M)}
    return [
        (a, b)
        for a in range(len(M))
        for b in range(len(M))
        if b != M[a]
        and pref_a[a].index(b) < pref_a[a].index(M[a])
        and pref_b[b].index(a) < pref_b[b].index(pareja_de_b[b])
    ]


def es_estable(M, pref_a, pref_b):
    """True si M no tiene pareja bloqueante. Cuesta O(n^2)."""
    n = len(M)
    rango_a = invertir(pref_a)
    rango_b = invertir(pref_b)
    pareja_de_b = [None] * n
    for a, b in enumerate(M):
        pareja_de_b[b] = a
    for a in range(n):
        for b in range(n):
            if (
                b != M[a]
                and rango_a[a][b] < rango_a[a][M[a]]
                and rango_b[b][a] < rango_b[b][pareja_de_b[b]]
            ):
                return False
    return True


def instancia(n, rng):
    return (
        [rng.sample(range(n), n) for _ in range(n)],
        [rng.sample(range(n), n) for _ in range(n)],
    )


def comprobar_contra_oraculo(rng, veces=200):
    """Compara el verificador con pares_bloqueantes en emparejamientos al azar."""
    distintos = 0
    for n in (2, 3, 5, 10):
        for _ in range(veces):
            pref_a, pref_b = instancia(n, rng)
            M = list(range(n))
            rng.shuffle(M)
            estable_rapido = es_estable(M, pref_a, pref_b)
            estable_oraculo = pares_bloqueantes(M, pref_a, pref_b) == []
            if estable_rapido != estable_oraculo:
                distintos += 1
            M_gs = gale_shapley(pref_a, pref_b)
            if es_estable(M_gs, pref_a, pref_b) != (
                pares_bloqueantes(M_gs, pref_a, pref_b) == []
            ):
                distintos += 1
    return distintos


def contar_error(n, veces, rng):
    atrapa = 0
    distintos_del_bueno = 0
    for _ in range(veces):
        pref_a, pref_b = instancia(n, rng)
        M_error = gale_shapley(pref_a, pref_b, error=True)
        M_bueno = gale_shapley(pref_a, pref_b, error=False)
        if M_error != M_bueno:
            distintos_del_bueno += 1
        if not es_estable(M_error, pref_a, pref_b):
            atrapa += 1
    return atrapa, distintos_del_bueno


def enumerar_n2():
    """Todas las instancias de n = 2, para ver cuándo el error se nota."""
    from itertools import permutations

    prefs = list(permutations(range(2)))
    total = 0
    inestables = 0
    for pa0 in prefs:
        for pa1 in prefs:
            for pb0 in prefs:
                for pb1 in prefs:
                    pref_a = [list(pa0), list(pa1)]
                    pref_b = [list(pb0), list(pb1)]
                    M = gale_shapley(pref_a, pref_b, error=True)
                    total += 1
                    if not es_estable(M, pref_a, pref_b):
                        inestables += 1
    return inestables, total


if __name__ == "__main__":
    rng = random.Random(10)
    distintos = comprobar_contra_oraculo(rng)
    print("diferencias con pares_bloqueantes:", distintos)

    print("n  atrapadas  de     distintas_del_bueno")
    for n in (2, 3, 5, 10):
        atrapa, distintos_del_bueno = contar_error(n, 10000, rng)
        print(f"{n:2d}  {atrapa:5d}     10000  {distintos_del_bueno:5d}")

    inestables, total = enumerar_n2()
    print(f"n=2 enumerado: {inestables} inestables de {total}")

    # Una instancia de n = 3 donde el error deja un emparejamiento inestable.
    pref_a = [[0, 1, 2], [0, 1, 2], [0, 1, 2]]
    pref_b = [[0, 1, 2], [1, 2, 0], [0, 1, 2]]
    M_error = gale_shapley(pref_a, pref_b, error=True)
    M_bueno = gale_shapley(pref_a, pref_b, error=False)
    print("ejemplo n=3 bueno", M_bueno, "error", M_error)
    print("bloqueantes del error", pares_bloqueantes(M_error, pref_a, pref_b))
