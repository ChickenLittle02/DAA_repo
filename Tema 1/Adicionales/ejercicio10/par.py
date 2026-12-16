"""Par más cercano en una dimensión: la traza del texto y el costo medido.

La traza no sortea: es 0, 8, 2, 11, 3. El repetido es 0, 6, 4, 4.
El orden que reconstruye siempre es 0, 2^(n-2), ..., 1.
Los puntos al azar salen de random.Random(20261110); cada permutación
usa random.Random(s) con s = 0, 1, 2.
"""

import math
import random

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


TRAZA = [0, 8, 2, 11, 3]
REPETIDO = [0, 6, 4, 4]
EMPATE = [0, 5, 10]
SEMILLA_PUNTOS = 20261110
SEMILLAS_ORDEN = (0, 1, 2)


def clave(x, delta):
    """Celda de lado delta/2. Con enteros, floor(2x/delta) sin pasar por float."""
    if isinstance(x, int) and isinstance(delta, int):
        return (2 * x) // delta
    return math.floor(x / (delta / 2))


def fuerza(xs):
    mejor = abs(xs[0] - xs[1])
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            d = abs(xs[i] - xs[j])
            if d < mejor:
                mejor = d
    return mejor


def correr(xs, trazar=True):
    """Rejilla de la sección 9, en la recta. Devuelve distancia, traza y cuentas.

    Una escritura es guardar un punto en la tabla. Una lectura es mirar una
    celda del bloque de cinco. Si la distancia llega a 0, se para: no hay
    lado con el que abrir otra rejilla.
    """
    pts = list(xs)
    n = len(pts)
    a, b = pts[0], pts[1]
    delta = abs(a - b)
    accesos = 0
    lecturas = 0
    escrituras = 0
    reconstrucciones = 0
    traza = []

    def anotar(entra, delta_antes, celda_p, vistos, delta_nuevo, escribe, corto):
        if not trazar:
            return
        if delta_nuevo == 0 or (isinstance(delta_nuevo, int) and delta_nuevo.bit_length() > 40):
            lado = None
        else:
            lado = delta_nuevo / 2
        traza.append(
            {
                "entra": entra,
                "insertados": puestos,
                "phi": n - puestos,
                "delta_antes": delta_antes,
                "delta": delta_nuevo,
                "lado": lado,
                "celda": celda_p,
                "vistos": vistos,
                "escrituras": escribe,
                "corto": corto,
                "rejilla": dict(rejilla),
            }
        )

    puestos = 2
    if delta == 0:
        rejilla = {}
        anotar(None, 0, None, [], 0, 0, True)
        return 0, traza, accesos, lecturas, escrituras, reconstrucciones

    rejilla = {clave(a, delta): a, clave(b, delta): b}
    escrituras += 2
    accesos += 2
    anotar(None, delta, None, [], delta, 2, False)

    for i in range(2, n):
        p = pts[i]
        puestos = i + 1
        antes = delta
        c = clave(p, delta)
        vistos = []
        mejor_q = None
        for dx in (-2, -1, 0, 1, 2):
            lecturas += 1
            accesos += 1
            q = rejilla.get(c + dx)
            if q is not None:
                d = abs(p - q)
                vistos.append((c + dx, q, d))
                if mejor_q is None or d < abs(p - mejor_q):
                    mejor_q = q
        if mejor_q is not None and abs(p - mejor_q) < delta:
            delta = abs(p - mejor_q)
            if delta == 0:
                anotar(p, antes, c, vistos, 0, 0, True)
                return 0, traza, accesos, lecturas, escrituras, reconstrucciones
            rejilla = {clave(q, delta): q for q in pts[: i + 1]}
            escribe = i + 1
            escrituras += escribe
            accesos += escribe
            reconstrucciones += 1
            anotar(p, antes, c, vistos, delta, escribe, False)
        else:
            rejilla[c] = p
            escrituras += 1
            accesos += 1
            anotar(p, antes, c, vistos, delta, 1, False)
    return delta, traza, accesos, lecturas, escrituras, reconstrucciones


def orden_malo(n):
    """0, luego la potencia 2^(n-2), y después las potencias hacia el 1."""
    return [0, 2 ** (n - 2)] + [2 ** (n - 2 - k) for k in range(1, n - 1)]


def cuantos_reconstruyen(xs):
    """Cuántos puntos, puestos al final, hacen bajar la distancia."""
    if len(xs) < 2:
        return 0
    cuenta = 0
    for i in range(len(xs)):
        resto = xs[:i] + xs[i + 1 :]
        antes = fuerza(resto)
        if fuerza(xs) < antes:
            cuenta += 1
    return cuenta


def imprimir_traza(titulo, xs):
    delta, traza, accesos, lecturas, escrituras, reconstrucciones = correr(xs)
    print(titulo)
    print(f"distancia {delta}, accesos {accesos}, lecturas {lecturas}, "
          f"escrituras {escrituras}, reconstrucciones {reconstrucciones}")
    print(f"{'paso':>4} {'entra':>6} {'i':>3} {'Φ':>3} {'δ':>6} {'lado':>6} "
          f"{'celda':>6} {'escribe':>8}  vistos")
    for k, p in enumerate(traza):
        entra = "—" if p["entra"] is None else str(p["entra"])
        celda = "—" if p["celda"] is None else str(p["celda"])
        lado = "—" if p["lado"] is None else f"{p['lado']:g}"
        vistos = ", ".join(f"{q}@{cell} d={d:g}" for cell, q, d in p["vistos"]) or "—"
        print(f"{k:>4} {entra:>6} {p['insertados']:>3} {p['phi']:>3} {p['delta']:>6g} "
              f"{lado:>6} {celda:>6} {p['escrituras']:>8}  {vistos}")
        print(f"      rejilla {sorted(p['rejilla'].items())}")
    print()
    return delta, traza, accesos, escrituras, reconstrucciones


def H(n):
    return sum(1 / k for k in range(1, n + 1))


def cota_reconstrucciones(n):
    """sum_{i=2}^{n-1} 2/(i+1) = 2 (H_n - 3/2)."""
    return 2 * (H(n) - 1.5)


def medir():
    print(f"{'n':>8} {'reconstr.':>10} {'2(H_n-3/2)':>12} {'2 ln n':>8} "
          f"{'accesos':>10} {'accesos/n':>10} {'malo, escr.':>12}")
    filas = []
    for n in (100, 1000, 10000, 100000):
        rng = random.Random(SEMILLA_PUNTOS)
        xs = [rng.random() for _ in range(n)]
        recons = []
        accesos = []
        for s in SEMILLAS_ORDEN:
            pts = list(xs)
            random.Random(s).shuffle(pts)
            _d, _t, acc, _lec, _esc, rec = correr(pts, trazar=False)
            recons.append(rec)
            accesos.append(acc)
            if n == 100 and _d != fuerza(pts):
                raise AssertionError("la medicion no coincide con la fuerza bruta")
        media_r = sum(recons) / len(recons)
        media_a = sum(accesos) / len(accesos)
        cota = cota_reconstrucciones(n)
        dos_ln = 2 * math.log(n)
        if n <= 1000:
            _d, _t, _a, _l, esc, rec_m = correr(orden_malo(n), trazar=False)
            if rec_m != n - 2 or esc != n * (n + 1) // 2 - 1:
                raise AssertionError((n, rec_m, esc))
        else:
            # La corrida de n <= 1000 cierra la cuenta. De ahí en adelante
            # cada inserción reconstruye y las escrituras son n(n+1)/2 - 1.
            esc = n * (n + 1) // 2 - 1
        filas.append((n, media_r, cota, dos_ln, media_a, media_a / n, esc))
        print(f"{n:>8} {media_r:>10.1f} {cota:>12.2f} {dos_ln:>8.2f} "
              f"{media_a:>10.0f} {media_a / n:>10.2f} {esc:>12}")
    print(f"puntos: random.Random({SEMILLA_PUNTOS}); "
          f"permutaciones: random.Random(s), s = {SEMILLAS_ORDEN}")
    print()
    return filas


def comprobar():
    d, traza_cinco, acc, esc, rec = imprimir_traza("traza 0, 8, 2, 11, 3", TRAZA)
    traza = traza_cinco
    if d != 1 or acc != 26 or esc != 11 or rec != 2:
        raise AssertionError((d, acc, esc, rec))
    if [p["phi"] for p in traza] != [3, 2, 1, 0]:
        raise AssertionError([p["phi"] for p in traza])
    if [p["delta"] for p in traza] != [8, 2, 2, 1]:
        raise AssertionError([p["delta"] for p in traza])
    if [p["escrituras"] for p in traza] != [2, 3, 1, 5]:
        raise AssertionError([p["escrituras"] for p in traza])
    if traza[1]["rejilla"] != {0: 0, 2: 2, 8: 8}:
        raise AssertionError(traza[1]["rejilla"])
    if traza[2]["rejilla"] != {0: 0, 2: 2, 8: 8, 11: 11}:
        raise AssertionError(traza[2]["rejilla"])
    if traza[3]["rejilla"] != {0: 0, 4: 2, 6: 3, 16: 8, 22: 11}:
        raise AssertionError(traza[3]["rejilla"])

    d, traza, acc, esc, rec = imprimir_traza("repetido 0, 6, 4, 4", REPETIDO)
    if d != 0 or not traza[-1]["corto"] or rec != 1:
        raise AssertionError((d, rec, traza[-1]))

    d, traza, acc, esc, rec = imprimir_traza("orden malo n = 5", orden_malo(5))
    if orden_malo(5) != [0, 8, 4, 2, 1]:
        raise AssertionError(orden_malo(5))
    if rec != 3 or esc != 14:
        raise AssertionError((rec, esc))

    if fuerza([2, 5, 5, 9]) != 0 or fuerza([2, 5, 8, 9]) != 1:
        raise AssertionError("reduccion")

    if cuantos_reconstruyen(EMPATE) != 1:
        raise AssertionError(cuantos_reconstruyen(EMPATE))
    if cuantos_reconstruyen([0, 1, 4]) != 2:
        raise AssertionError(cuantos_reconstruyen([0, 1, 4]))

    rng = random.Random(SEMILLA_PUNTOS)
    fallos = 0
    prueba = 0
    for n in (8, 20, 40):
        for _ in range(30):
            xs = [rng.random() for _ in range(n)]
            random.Random(prueba).shuffle(xs)
            prueba += 1
            d, _t, _a, _l, _e, _r = correr(xs)
            if d != fuerza(xs):
                fallos += 1
            if cuantos_reconstruyen(xs) > 2:
                raise AssertionError("mas de dos puntos reconstruyen")
    print(f"fallos contra la fuerza bruta, 90 instancias: {fallos}")
    print()
    return traza_cinco


def graficar(traza_cinco):
    fig, ejes = plt.subplots(1, 2, figsize=(10.2, 4.3))

    ax = ejes[0]
    deltas = [8, 2, 2, 1]
    ax.plot([0, 1, 2, 3], deltas, color="#2563eb", linewidth=2, marker="o")
    for x, dlt in zip((0, 1, 2, 3), deltas):
        ax.annotate(str(dlt), (x, dlt), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels(["0 y 8", "entra 2", "entra 11", "entra 3"])
    ax.set_ylim(0, 10)
    ax.set_ylabel("δ")
    ax.set_title("δ en 0, 8, 2, 11, 3")
    ax.grid(True, linewidth=0.4, alpha=0.4)

    ax = ejes[1]
    ns = [50, 100, 200, 400, 800]
    medias = []
    for n in ns:
        rng = random.Random(SEMILLA_PUNTOS)
        xs = [rng.random() for _ in range(n)]
        accs = []
        for s in SEMILLAS_ORDEN:
            pts = list(xs)
            random.Random(s).shuffle(pts)
            _d, _t, acc, _l, _e, _r = correr(pts, trazar=False)
            accs.append(acc)
        medias.append(sum(accs) / len(accs))
    malos = []
    for n in ns:
        _d, _t, acc, _l, esc, rec = correr(orden_malo(n), trazar=False)
        if esc != n * (n + 1) // 2 - 1 or rec != n - 2:
            raise AssertionError((n, esc, rec))
        malos.append(acc)
    por_n = [m / n for m, n in zip(medias, ns)]
    malos_n = [m / n for m, n in zip(malos, ns)]
    ax.plot(ns, por_n, color="#2563eb", linewidth=2, marker="o", label="permutación aleatoria")
    ax.plot(ns, malos_n, color="#ea580c", linewidth=2, marker="o", label="orden $0,\\ 2^{n-2},\\ldots,1$")
    ax.set_xscale("log", base=2)
    ax.set_xticks(ns)
    ax.set_xticklabels([str(n) for n in ns])
    ax.set_xlabel("n")
    ax.set_ylabel("accesos / n")
    ax.set_title("El azar se queda en una constante")
    ax.legend(frameon=False, fontsize=8)
    print("accesos/n aleatorios", list(zip(ns, [round(m, 2) for m in por_n])))
    print("accesos/n orden malo", list(zip(ns, [round(m, 2) for m in malos_n])))
    ax.grid(True, linewidth=0.4, alpha=0.4, which="both")

    fig.tight_layout()
    fig.savefig("costo.png", dpi=140)
    print("guardado costo.png")
    print("traza usada en la figura:", [p["delta"] for p in traza_cinco])


def main():
    traza = comprobar()
    medir()
    graficar(traza)


if __name__ == "__main__":
    main()
