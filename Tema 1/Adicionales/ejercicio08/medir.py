"""Traza, generadores y la tabla de fallos del atajo.

Semilla 20261108 para las 20 000 instancias de cada fila.
El ejemplo de dos frecuentes usa Random(42), el mismo de testTrue.
El ejemplo binario que sí falla usa Random(7).
Volver a ejecutar imprime la misma traza, los mismos ejemplos y la misma tabla.
"""

import random
from collections import Counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEMILLA = 20261108
SEMILLA_DOS = 42
SEMILLA_BINARIO = 7
N_PRUEBAS = 20000
TAMANIOS = (9, 30)
TRAZA = ["A", "B", "C", "A", "A", "B"]


def primera_pasada(A):
    c1 = c2 = None
    cnt1 = cnt2 = 0
    for x in A:
        if c1 == x:
            cnt1 += 1
        elif c2 == x:
            cnt2 += 1
        elif cnt1 == 0:
            c1, cnt1 = x, 1
        elif cnt2 == 0:
            c2, cnt2 = x, 1
        else:
            cnt1 -= 1
            cnt2 -= 1
            if cnt1 == 0:
                c1 = None
            if cnt2 == 0:
                c2 = None
    candidatos = []
    if c1 is not None:
        candidatos.append(c1)
    if c2 is not None and c2 != c1:
        candidatos.append(c2)
    return c1, cnt1, c2, cnt2, candidatos


def atajo(A):
    *_, candidatos = primera_pasada(A)
    return sorted(candidatos)


def solucion_correcta(A):
    n = len(A)
    *_, candidatos = primera_pasada(A)
    cuenta = Counter(A)
    return sorted(c for c in candidatos if cuenta[c] > n // 3)


def frecuentes_reales(A):
    n = len(A)
    cuenta = Counter(A)
    return sorted(x for x, k in cuenta.items() if k > n // 3)


def trazar(A):
    """Una fila por elemento. Comprueba i = 3g + copias en cada prefijo."""
    c1 = c2 = None
    cnt1 = cnt2 = 0
    g = 0
    filas = [("0", "—", "—", 0, "—", 0, 0, 0, "inicio")]
    for i, x in enumerate(A, start=1):
        nota = ""
        if c1 == x:
            cnt1 += 1
            nota = "ya era c1"
        elif c2 == x:
            cnt2 += 1
            nota = "ya era c2"
        elif cnt1 == 0:
            c1, cnt1 = x, 1
            nota = "entra en c1"
        elif cnt2 == 0:
            c2, cnt2 = x, 1
            nota = "entra en c2"
        else:
            trio = (c1, c2, x)
            g += 1
            cnt1 -= 1
            cnt2 -= 1
            if cnt1 == 0:
                c1 = None
            if cnt2 == 0:
                c2 = None
            nota = f"trío {trio[0]}, {trio[1]}, {trio[2]}"
        copias = cnt1 + cnt2
        assert i == 3 * g + copias, (i, g, copias)
        filas.append(
            (
                str(i),
                x,
                "—" if c1 is None else c1,
                cnt1,
                "—" if c2 is None else c2,
                cnt2,
                g,
                3 * g + copias,
                nota,
            )
        )
    return filas


def imprimir_traza(A):
    print("Traza de", " ".join(A))
    print(
        f"{'paso':>4}  {'x':>3}  {'c1':>3}  {'cnt1':>4}  {'c2':>3}  {'cnt2':>4}  "
        f"{'g':>2}  {'3g+copias':>9}  nota"
    )
    for paso, x, c1, cnt1, c2, cnt2, g, total, nota in trazar(A):
        print(
            f"{paso:>4}  {x:>3}  {c1:>3}  {cnt1:>4}  {c2:>3}  {cnt2:>4}  "
            f"{g:>2}  {total:>9}  {nota}"
        )
    n = len(A)
    print(f"umbral: más de {n // 3}")
    print("atajo (sin contar):", atajo(A))
    print("con la segunda pasada:", solucion_correcta(A))
    print("contando todo el arreglo:", frecuentes_reales(A))
    print()


def _simbolos(tam):
    return [f"s{i}" for i in range(tam)]


def gen_aleatorio(n, alfabeto, rng):
    simbolos = _simbolos(alfabeto)
    return [rng.choice(simbolos) for _ in range(n)]


def gen_un_frecuente(n, alfabeto, rng):
    simbolos = _simbolos(alfabeto)
    k = n // 3 + 1
    resto = simbolos[1:] or simbolos
    A = [simbolos[0]] * k
    while len(A) < n:
        A.append(rng.choice(resto))
    rng.shuffle(A)
    return A


def gen_dos_frecuentes(n, alfabeto, rng):
    simbolos = _simbolos(max(alfabeto, 2))
    k = n // 3 + 1
    A = [simbolos[0]] * k + [simbolos[1]] * k
    resto = simbolos[2:] or simbolos[:1]
    while len(A) < n:
        A.append(rng.choice(resto))
    # Si por el redondeo nos pasamos, no debería ocurrir: 2k = 2(n//3+1) ≤ n
    # para n ≥ 2. Con n = 9, 2*4 = 8 ≤ 9. Con n = 30, 2*11 = 22 ≤ 30.
    if len(A) > n:
        raise ValueError(f"dos frecuentes no caben: n={n}, llevamos {len(A)}")
    rng.shuffle(A)
    return A


GENERADORES = (
    ("alfabeto binario", lambda n, rng: gen_aleatorio(n, 2, rng)),
    ("alfabeto ternario", lambda n, rng: gen_aleatorio(n, 3, rng)),
    ("alfabeto de 20 símbolos", lambda n, rng: gen_aleatorio(n, 20, rng)),
    ("un frecuente plantado", lambda n, rng: gen_un_frecuente(n, 5, rng)),
    ("dos frecuentes plantados", lambda n, rng: gen_dos_frecuentes(n, 5, rng)),
)


def medir(n_pruebas=N_PRUEBAS, semilla=SEMILLA):
    rng = random.Random(semilla)
    print(f"Semilla de la tabla: {semilla}. Instancias por celda: {n_pruebas}.")
    filas = []
    for nombre, gen in GENERADORES:
        fila = {"nombre": nombre}
        for n in TAMANIOS:
            fallos_atajo = 0
            fallos_verificada = 0
            for _ in range(n_pruebas):
                A = gen(n, rng)
                real = frecuentes_reales(A)
                if atajo(A) != real:
                    fallos_atajo += 1
                if solucion_correcta(A) != real:
                    fallos_verificada += 1
            fila[n] = 100.0 * fallos_atajo / n_pruebas
            fila[f"verif{n}"] = fallos_verificada
        filas.append(fila)
        print(
            f"{nombre:<28}  n=9: {fila[9]:6.2f}%   n=30: {fila[30]:6.2f}%   "
            f"fallos de la versión con segunda pasada: "
            f"{fila['verif9']} y {fila['verif30']}"
        )
    return filas


def ejemplo_dos_frecuentes():
    rng = random.Random(SEMILLA_DOS)
    A = gen_dos_frecuentes(9, 5, rng)
    print(
        f"Dos frecuentes, semilla {SEMILLA_DOS}, n=9. "
        "Cada uno de s0 y s1 aparece 4 veces, y 4 > 9//3."
    )
    print("arreglo:", " ".join(A))
    print("atajo:", atajo(A))
    print("real: ", frecuentes_reales(A))
    print("coinciden:", atajo(A) == frecuentes_reales(A))
    print()


def ejemplo_binario_que_falla():
    rng = random.Random(SEMILLA_BINARIO)
    for intento in range(1, 10001):
        A = gen_aleatorio(9, 2, rng)
        if atajo(A) != frecuentes_reales(A):
            print(
                f"Binario que sí atrapa el error. Semilla {SEMILLA_BINARIO}, "
                f"intento {intento}, n=9."
            )
            print("arreglo:", " ".join(A))
            print("atajo:", atajo(A))
            print("real: ", frecuentes_reales(A))
            print()
            return
    raise RuntimeError("en 10000 binarios de n=9 el atajo no falló")


def grafico(filas):
    nombres = [f["nombre"] for f in filas]
    y = list(range(len(nombres)))
    fig, ax = plt.subplots(figsize=(9.2, 4.4))
    alto = 0.36
    ax.barh(
        [i + alto / 2 for i in y],
        [f[9] for f in filas],
        height=alto,
        color="#4c78a8",
        label="n = 9",
    )
    ax.barh(
        [i - alto / 2 for i in y],
        [f[30] for f in filas],
        height=alto,
        color="#f2a65a",
        label="n = 30",
    )
    ax.set_yticks(y)
    ax.set_yticklabels(nombres)
    ax.set_xlabel("Porcentaje de arreglos en los que el atajo se equivoca")
    ax.set_xlim(0, 100)
    ax.set_title(
        f"Atajo sin la segunda pasada. {N_PRUEBAS} arreglos por barra, semilla {SEMILLA}."
    )
    ax.legend(loc="lower right")
    ax.grid(axis="x", linestyle="--", alpha=0.5)
    fig.tight_layout()
    fig.savefig("fallos_generadores.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    imprimir_traza(TRAZA)
    ejemplo_dos_frecuentes()
    ejemplo_binario_que_falla()
    resultados = medir()
    grafico(resultados)
    print("Gráfico guardado en fallos_generadores.png")
