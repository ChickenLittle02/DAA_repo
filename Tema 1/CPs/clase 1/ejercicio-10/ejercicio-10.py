import random
import time
from pathlib import Path

import matplotlib.pyplot as plt

rng = random.Random(0)
BITS = [2 ** k for k in range(6, 21, 2)]
OUT = Path(__file__).resolve().parent


def entero_de_b_bits(b):
    return rng.getrandbits(b - 1) | (1 << (b - 1))


def mejor_tiempo(operacion, repeticiones, pruebas):
    mejor = None
    for _ in range(pruebas):
        inicio = time.perf_counter()
        operacion(repeticiones)
        duracion = time.perf_counter() - inicio
        if mejor is None or duracion < mejor:
            mejor = duracion
    return mejor / repeticiones


def medir(x, y, suma):
    if suma:
        def una(_n, x=x, y=y):
            return x + y

        def lote(n, x=x, y=y):
            s = 0
            for _ in range(n):
                s = x + y
            return s
    else:
        def una(_n, x=x, y=y):
            return x * y

        def lote(n, x=x, y=y):
            s = 0
            for _ in range(n):
                s = x * y
            return s

    una(1)
    prueba = time.perf_counter()
    una(1)
    una_vez = time.perf_counter() - prueba
    if una_vez < 0.002:
        repeticiones = max(1, int(0.05 / max(una_vez, 1e-7)))
        repeticiones = min(repeticiones, 200_000)
    else:
        repeticiones = 3
    return mejor_tiempo(lote, repeticiones, 5), repeticiones


def main():
    filas = []
    for b in BITS:
        x = entero_de_b_bits(b)
        y = entero_de_b_bits(b)
        t_suma, n_suma = medir(x, y, True)
        t_mul, n_mul = medir(x, y, False)
        filas.append((b, t_suma, t_mul, n_suma, n_mul))
        print(f"b={b:8d}  suma={t_suma:.6e}s  mul={t_mul:.6e}s", flush=True)

    datos = OUT / "ejercicio-10-tiempos.txt"
    with datos.open("w", encoding="utf-8") as f:
        f.write("bits\tsuma_s\tmul_s\treps_suma\treps_mul\n")
        for b, t_suma, t_mul, n_suma, n_mul in filas:
            f.write(f"{b}\t{t_suma:.8e}\t{t_mul:.8e}\t{n_suma}\t{n_mul}\n")

    def pendientes(tiempos):
        out = []
        for (b1, t1), (b2, t2) in zip(BITS, BITS[1:]):
            i1 = BITS.index(b1)
            pendiente = (math_log(tiempos[i1 + 1]) - math_log(tiempos[i1])) / (
                math_log(b2) - math_log(b1)
            )
            out.append((b1, b2, pendiente))
        return out

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.loglog(BITS, [t for _, t, _, _, _ in filas], "o-", label="x + y")
    ax.loglog(BITS, [t for _, _, t, _, _ in filas], "s-", label="x * y")
    ax.set_xlabel("bits del entero")
    ax.set_ylabel("tiempo mínimo por operación (segundos)")
    ax.set_title("Suma y multiplicación de enteros, escala log-log")
    ax.legend()
    ax.grid(True, which="both", ls=":")
    fig.tight_layout()
    fig.savefig(OUT / "ejercicio-10-grafica.png", dpi=140)
    print("listo", OUT)


def math_log(x):
    import math
    return math.log(x)


if __name__ == "__main__":
    main()
