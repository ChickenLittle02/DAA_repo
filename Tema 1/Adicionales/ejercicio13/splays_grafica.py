"""Acceso secuencial 1..n sobre camino(n), hasta n = 10^5.

Mide las rotaciones reales, la cota del lema de acceso n(3 log2 n + 1),
el promedio por acceso y el potencial antes y después de la ronda.
Grafica la razón cota/medido contra log2 n y ajusta una recta.
"""

import math

import matplotlib.pyplot as plt
import numpy as np


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None


class SplayTree:
    def __init__(self):
        self.root = None
        self.rotations = 0

    def build_camino(self, n):
        """camino(n): raíz n, y cada clave k es el hijo izquierdo de k+1."""
        if n <= 0:
            return
        self.root = Node(n)
        curr = self.root
        for k in range(n - 1, 0, -1):
            node = Node(k)
            curr.left = node
            node.parent = curr
            curr = node

    def _rotate_right(self, x):
        y = x.left
        x.left = y.right
        if y.right:
            y.right.parent = x
        y.parent = x.parent
        if not x.parent:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y
        self.rotations += 1

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        if y.left:
            y.left.parent = x
        y.parent = x.parent
        if not x.parent:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y
        self.rotations += 1

    def splay(self, x):
        while x.parent:
            p = x.parent
            g = p.parent
            if not g:  # Zig
                if x == p.left:
                    self._rotate_right(p)
                else:
                    self._rotate_left(p)
            elif x == p.left and p == g.left:  # Zig-zig izquierda
                self._rotate_right(g)
                self._rotate_right(p)
            elif x == p.right and p == g.right:  # Zig-zig derecha
                self._rotate_left(g)
                self._rotate_left(p)
            elif x == p.right and p == g.left:  # Zig-zag
                self._rotate_left(p)
                self._rotate_right(g)
            else:
                self._rotate_right(p)
                self._rotate_left(g)

    def access(self, key):
        curr = self.root
        while curr:
            if key == curr.key:
                self.splay(curr)
                return
            elif key < curr.key:
                curr = curr.left
            else:
                curr = curr.right


def potencial(root):
    """Φ = Σ log2 s(v), en un recorrido postorden iterativo."""
    total = 0.0
    sizes = {}
    stack = [(root, False)]
    while stack:
        node, visitado = stack.pop()
        if node is None:
            continue
        if not visitado:
            stack.append((node, True))
            stack.append((node.right, False))
            stack.append((node.left, False))
        else:
            sz = 1 + sizes.get(node.left, 0) + sizes.get(node.right, 0)
            sizes[node] = sz
            total += math.log2(sz)
    return total


def es_camino(root, n):
    """True si el árbol es otra vez el camino izquierdo n, n-1, ..., 1."""
    node = root
    esperado = n
    while node is not None:
        if node.key != esperado or node.right is not None:
            return False
        node = node.left
        esperado -= 1
    return esperado == 0


def medir(n):
    tree = SplayTree()
    tree.build_camino(n)
    phi_inicial = potencial(tree.root)

    for k in range(1, n + 1):
        tree.access(k)

    medido = tree.rotations
    phi_final = potencial(tree.root)
    log_n = math.log2(n)
    # Suma de las cotas por acceso del lema: cada una es ≤ 3 log2 n + 1.
    cota = n * (3 * log_n + 1)
    return {
        "n": n,
        "log_n": log_n,
        "medido": medido,
        "por_acceso": medido / n,
        "cota": cota,
        "razon": cota / medido,
        "phi_inicial": phi_inicial,
        "phi_final": phi_final,
        "vuelve_a_camino": es_camino(tree.root, n),
    }


def main():
    ns = [100, 200, 400, 800, 1600, 3200, 6400, 12500, 25000, 50000, 100000]

    filas = []
    cabecera = (
        f"{'n':>8} | {'log2 n':>8} | {'medido':>10} | {'por acceso':>10} | "
        f"{'cota':>12} | {'razón':>8} | {'Φ inicial':>12} | {'Φ final':>12} | camino"
    )
    print(cabecera)
    print("-" * len(cabecera))

    for n in ns:
        fila = medir(n)
        filas.append(fila)
        print(
            f"{fila['n']:8d} | {fila['log_n']:8.2f} | {fila['medido']:10d} | "
            f"{fila['por_acceso']:10.3f} | {fila['cota']:12.1f} | {fila['razon']:8.2f} | "
            f"{fila['phi_inicial']:12.1f} | {fila['phi_final']:12.1f} | "
            f"{'sí' if fila['vuelve_a_camino'] else 'no'}"
        )

    # La razón contra log2 n. Si lo que sobra es un factor logarítmico,
    # estos puntos caen sobre una recta de pendiente distinta de cero.
    x = np.array([f["log_n"] for f in filas])
    y = np.array([f["razon"] for f in filas])
    pendiente, intercepto = np.polyfit(x, y, 1)
    r_cuadrado = np.corrcoef(x, y)[0, 1] ** 2
    print()
    print(f"Ajuste: razón = {pendiente:.3f} · log2(n) + {intercepto:.3f}")
    print(f"R^2 = {r_cuadrado:.5f}")

    plt.figure(figsize=(11, 6.5))
    plt.plot(x, y, "o", color="#1f77b4", markersize=7, zorder=3, label="Datos medidos (cota / medido)")
    plt.plot(
        x,
        pendiente * x + intercepto,
        "--",
        color="#d62728",
        linewidth=1.8,
        label=(
            f"Ajuste lineal: y = {pendiente:.3f}·log₂(n) + {intercepto:.3f}"
            f" ($R^2$ = {r_cuadrado:.5f})"
        ),
    )

    # Un rótulo por cada n, alternando arriba y abajo para que no se pisen.
    y_min, y_max = float(y.min()), float(y.max())
    holgura = 0.12 * (y_max - y_min)
    for i, fila in enumerate(filas):
        arriba = i % 2 == 0
        plt.annotate(
            f"n={fila['n']:,}".replace(",", " "),
            (x[i], y[i]),
            textcoords="offset points",
            xytext=(0, 10 if arriba else -16),
            ha="center",
            va="bottom" if arriba else "top",
            fontsize=8,
            color="#333333",
        )
    plt.ylim(y_min - holgura, y_max + holgura)

    plt.title("Razón (Cota del Lema / Rotaciones Medidas) vs. $\\log_2 n$", fontsize=13, pad=12)
    plt.xlabel("$\\log_2 n$", fontsize=11)
    plt.ylabel("Razón cota / medido", fontsize=11)
    plt.grid(True, linestyle=":", alpha=0.7)
    plt.legend(fontsize=10, loc="upper left")
    plt.tight_layout()
    plt.savefig("razon_cota_medido.png", dpi=300)
    if plt.get_backend().lower() != "agg":
        plt.show()


if __name__ == "__main__":
    main()
