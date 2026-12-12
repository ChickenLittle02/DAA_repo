"""Mayor tamaño que cabe en un presupuesto, sección 7 de la conferencia 1.

La máquina hace 10^9 operaciones por segundo. Una hora son 3600 * 10^9
operaciones. No hay sorteo: la misma búsqueda devuelve la misma tabla.
"""

import math

import matplotlib.pyplot as plt


def mayor_n(costo, presupuesto):
    """El mayor entero n con costo(n) <= presupuesto."""
    alto = 2
    while costo(alto) <= presupuesto:
        alto *= 2
    bajo = alto // 2
    while bajo + 1 < alto:
        medio = (bajo + alto) // 2
        if costo(medio) <= presupuesto:
            bajo = medio
        else:
            alto = medio
    return bajo


def costo_n2(n):
    return n * n


def costo_nlogn(n):
    return n * math.log2(n)


HORA = 3600 * 10**9
RAIZ_1000 = math.sqrt(1000)


def fila(costo, presupuesto):
    lento = mayor_n(costo, presupuesto)
    rapido = mayor_n(costo, presupuesto * 1000)
    return lento, rapido, rapido / lento


def main():
    print("presupuesto 100 operaciones, luego 1000 veces ese presupuesto")
    for nombre, costo in (("n^2", costo_n2), ("n log2 n", costo_nlogn)):
        lento, rapido, factor = fila(costo, 100)
        print(f"  {nombre}: {lento} -> {rapido}  factor {factor:.4f}")

    print(f"\nuna hora = {HORA} operaciones  (10^9 por segundo)")
    print(f"{'costo':>10} {'1x':>18} {'10x':>18} {'1000x':>18} {'factor 1000x':>14}")
    for nombre, costo in (("n^2", costo_n2), ("n log2 n", costo_nlogn)):
        ns = [mayor_n(costo, HORA * k) for k in (1, 10, 1000)]
        print(
            f"{nombre:>10} {ns[0]:>18} {ns[1]:>18} {ns[2]:>18} "
            f"{ns[2] / ns[0]:>14.4f}"
        )
    print(f"sqrt(1000) = {RAIZ_1000:.6f}")

    graficar()


def graficar():
    ks = [10 ** (i / 40) for i in range(0, 121)]  # 1 .. 1000
    factor_n2 = []
    factor_log = []
    base_n2 = mayor_n(costo_n2, HORA)
    base_log = mayor_n(costo_nlogn, HORA)
    for k in ks:
        factor_n2.append(mayor_n(costo_n2, HORA * k) / base_n2)
        factor_log.append(mayor_n(costo_nlogn, HORA * k) / base_log)

    # A k = 1000 el factor de n log n cambia con el n de la máquina lenta.
    presupuestos = [10**e for e in range(2, 16)]
    presupuestos.append(HORA)
    puntos_log = []
    for presupuesto in presupuestos:
        lento, _, factor = fila(costo_nlogn, presupuesto)
        puntos_log.append((lento, factor, presupuesto == HORA, presupuesto == 100))

    fig, ejes = plt.subplots(1, 2, figsize=(10.2, 4.3))

    ax = ejes[0]
    ax.plot(ks, ks, color="#94a3b8", linestyle="--", linewidth=1.2, label="lineal, factor k")
    ax.plot(ks, factor_log, color="#ea580c", linewidth=2, label="n log₂ n")
    ax.plot(ks, factor_n2, color="#2563eb", linewidth=2, label="n²")
    ax.scatter([1000], [factor_log[-1]], color="#ea580c", zorder=3)
    ax.scatter([1000], [factor_n2[-1]], color="#2563eb", zorder=3)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1, 1000)
    ax.set_xlabel("veces más rápida, k")
    ax.set_ylabel("veces que crece el tamaño")
    ax.set_title("Partiendo de una hora")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, which="both", linewidth=0.4, alpha=0.4)

    ax = ejes[1]
    xs = [p[0] for p in puntos_log]
    ys = [p[1] for p in puntos_log]
    ax.plot(xs, ys, color="#ea580c", linewidth=2, label="n log₂ n, k = 1000")
    ax.axhline(RAIZ_1000, color="#2563eb", linewidth=2, label="n², √1000")
    ax.axhline(1000, color="#94a3b8", linestyle="--", linewidth=1.2, label="lineal, 1000")
    for lento, factor, es_hora, es_cien in puntos_log:
        if es_hora or es_cien:
            ax.scatter([lento], [factor], color="#ea580c", zorder=3)
            texto = "una hora" if es_hora else "100 operaciones"
            ax.annotate(
                texto,
                (lento, factor),
                textcoords="offset points",
                xytext=(8, -12 if es_hora else 8),
                fontsize=8,
            )
    ax.set_xscale("log")
    ax.set_ylim(0, 1100)
    ax.set_xlabel("n de la máquina lenta")
    ax.set_ylabel("factor al ser 1000 veces más rápida")
    ax.set_title("El factor de n log₂ n depende de n")
    ax.legend(frameon=False, fontsize=8)
    ax.grid(True, which="both", linewidth=0.4, alpha=0.4)

    fig.tight_layout()
    fig.savefig("factores_hora.png", dpi=140)
    print("\nguardado factores_hora.png")


if __name__ == "__main__":
    main()
