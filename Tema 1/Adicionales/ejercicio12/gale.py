"""Gale-Shapley con listas incompletas.

No sortea. El caso del texto es el de abajo: a3 no lista a b3, b1 no lista
a a3, y la cola de libres empieza en a1, a2, a3. La pila recorre la misma
instancia y deja el mismo emparejamiento. Volver a ejecutarlo imprime la
misma tabla.
"""

from collections import deque


PREF_A = [
    [0, 1],       # a1: b1 > b2
    [0, 1],       # a2: b1 > b2
    [1, 0],       # a3: b2 > b1
]
PREF_B = [
    [1, 0],       # b1: a2 > a1. No lista a a3.
    [0, 2, 1],    # b2: a1 > a3 > a2
    [2],          # b3: a3. a3 no lo lista.
]

NOMBRE_A = ["a1", "a2", "a3"]
NOMBRE_B = ["b1", "b2", "b3"]


def gale_shapley(pref_a, pref_b, orden="cola"):
    """Aceptación diferida con listas incompletas.

    Un proponente libre propone solo dentro de su lista. Un receptor
    rechaza a quien no lista, aunque esté solo. Devuelve la pareja de
    cada proponente (None si se queda solo), el Φ final y la traza.
    Φ es el número de propuestas que todavía se pueden hacer.
    """
    rango = []
    for lista in pref_b:
        lugar = {a: i for i, a in enumerate(lista)}
        rango.append(lugar)

    siguiente = [0] * len(pref_a)
    pareja_de_b = [None] * len(pref_b)
    pareja_de_a = [None] * len(pref_a)
    phi = sum(len(lista) for lista in pref_a)
    libres = deque(i for i in range(len(pref_a)) if pref_a[i])
    traza = []

    while libres:
        if orden == "pila":
            a = libres.pop()
        else:
            a = libres.popleft()
        if siguiente[a] >= len(pref_a[a]):
            continue
        b = pref_a[a][siguiente[a]]
        siguiente[a] += 1
        phi -= 1
        actual = pareja_de_b[b]
        if a not in rango[b]:
            que = "rechaza: no lo lista"
            if siguiente[a] < len(pref_a[a]):
                libres.append(a)
        elif actual is None or rango[b][a] < rango[b][actual]:
            if actual is None:
                que = "acepta"
            else:
                que = "cambia"
                pareja_de_a[actual] = None
                if siguiente[actual] < len(pref_a[actual]):
                    libres.append(actual)
            pareja_de_b[b] = a
            pareja_de_a[a] = b
        else:
            que = "rechaza: prefiere a su pareja"
            if siguiente[a] < len(pref_a[a]):
                libres.append(a)
        traza.append({
            "a": a,
            "b": b,
            "tenia": actual,
            "queda": pareja_de_b[b],
            "phi": phi,
            "que": que,
            "libres": list(libres),
            "pareja": list(pareja_de_a),
        })

    return pareja_de_a, phi, traza


def prefiere(lista, x, actual):
    """True si x le gana a actual. None es quedarse solo, por debajo de la lista."""
    if x not in lista:
        return False
    if actual is None:
        return True
    return lista.index(x) < lista.index(actual)


def bloqueantes(pareja_de_a, pref_a, pref_b):
    """Pares (a, b) que se prefieren por encima de lo que tienen, solos incluidos."""
    pareja_de_b = {}
    for a, b in enumerate(pareja_de_a):
        if b is not None:
            pareja_de_b[b] = a
    pares = []
    for a in range(len(pref_a)):
        for b in range(len(pref_b)):
            if pareja_de_a[a] == b:
                continue
            actual_b = pareja_de_b.get(b)
            if prefiere(pref_a[a], b, pareja_de_a[a]) and prefiere(pref_b[b], a, actual_b):
                pares.append((a, b))
    return pares


def _nombre(lado, i):
    if i is None:
        return "—"
    return (NOMBRE_A if lado == "a" else NOMBRE_B)[i]


def tabla(traza):
    lineas = [
        "| paso | propone | a | tenía | se queda con | Φ | qué pasa |",
        "|---:|---|---|---|---|---:|---|",
    ]
    for i, paso in enumerate(traza, 1):
        lineas.append(
            f"| {i} | {_nombre('a', paso['a'])} | {_nombre('b', paso['b'])} | "
            f"{_nombre('a', paso['tenia'])} | {_nombre('a', paso['queda'])} | "
            f"{paso['phi']} | {paso['que']} |"
        )
    return "\n".join(lineas)


def juicio(pareja_de_a, pref_a, pref_b):
    """Una línea por par que no está junto. La usa la tabla del texto."""
    pareja_de_b = {}
    for a, b in enumerate(pareja_de_a):
        if b is not None:
            pareja_de_b[b] = a
    lineas = []
    for a in range(len(pref_a)):
        for b in range(len(pref_b)):
            if pareja_de_a[a] == b:
                continue
            actual_b = pareja_de_b.get(b)
            quiere_a = prefiere(pref_a[a], b, pareja_de_a[a])
            quiere_b = prefiere(pref_b[b], a, actual_b)
            if quiere_a and quiere_b:
                razon = "bloquea"
            elif not quiere_a and not quiere_b:
                razon = "ninguno prefiere al otro"
            elif not quiere_a:
                razon = f"{_nombre('a', a)} no lo prefiere a lo que tiene"
            else:
                razon = f"{_nombre('b', b)} no lo prefiere a lo que tiene"
            lineas.append((a, b, razon))
    return lineas


def main():
    phi0 = sum(len(lista) for lista in PREF_A)
    pareja, phi, traza = gale_shapley(PREF_A, PREF_B, orden="cola")
    print(f"Φ inicial = {phi0}")
    print(tabla(traza))
    print("emparejamiento:", [
        f"{_nombre('a', a)}–{_nombre('b', b)}" if b is not None else f"{_nombre('a', a)} solo"
        for a, b in enumerate(pareja)
    ])
    print("Φ final =", phi)
    print("bloqueantes:", bloqueantes(pareja, PREF_A, PREF_B))
    for a, b, razon in juicio(pareja, PREF_A, PREF_B):
        print(f"{_nombre('a', a)}–{_nombre('b', b)}: {razon}")

    assert phi0 == 6
    assert [p["phi"] for p in traza] == [5, 4, 3, 2, 1]
    assert [(p["a"], p["b"], p["que"]) for p in traza] == [
        (0, 0, "acepta"),
        (1, 0, "cambia"),
        (2, 1, "acepta"),
        (0, 1, "cambia"),
        (2, 0, "rechaza: no lo lista"),
    ]
    assert pareja == [1, 0, None]
    assert phi == 1
    assert bloqueantes(pareja, PREF_A, PREF_B) == []
    assert [razon for _, _, razon in juicio(pareja, PREF_A, PREF_B)] == [
        "b1 no lo prefiere a lo que tiene",
        "ninguno prefiere al otro",
        "ninguno prefiere al otro",
        "ninguno prefiere al otro",
        "b1 no lo prefiere a lo que tiene",
        "b2 no lo prefiere a lo que tiene",
        "a3 no lo prefiere a lo que tiene",
    ]

    # a1 con b1 y a3 con b2 deja libre a a2, y (a2, b1) bloquea.
    inestable = [0, None, 1]
    assert bloqueantes(inestable, PREF_A, PREF_B) == [(1, 0)]

    pareja_pila, phi_pila, traza_pila = gale_shapley(PREF_A, PREF_B, orden="pila")
    assert pareja_pila == pareja
    assert bloqueantes(pareja_pila, PREF_A, PREF_B) == []
    assert phi_pila == 1
    assert len(traza_pila) == 5
    print("pila: mismo emparejamiento, 5 propuestas, Φ final 1, sin bloqueantes")


if __name__ == "__main__":
    main()
