"""Cola doble con dos pilas: mudanza a la mitad y mudanza ingenua."""

from collections import deque


class ColaDoble:
    """Cola doble con una pila izquierda y una pila derecha.

    El tope de la izquierda es el extremo izquierdo. El tope de la derecha es
    el extremo derecho. Cada método devuelve el costo real: cuántos push y pop
    hizo, contando también la pila auxiliar de la mudanza.
    """

    def __init__(self, ingenua=False):
        self.izquierda = []
        self.derecha = []
        self.ingenua = ingenua

    def insertar_izquierda(self, x):
        self.izquierda.append(x)
        return 1

    def insertar_derecha(self, x):
        self.derecha.append(x)
        return 1

    def sacar_izquierda(self):
        costo = 0
        if not self.izquierda:
            costo += self._mudanza_hacia_izquierda()
        self.izquierda.pop()
        return costo + 1

    def sacar_derecha(self):
        costo = 0
        if not self.derecha:
            costo += self._mudanza_hacia_derecha()
        self.derecha.pop()
        return costo + 1

    def potencial(self):
        return 8 * abs(len(self.izquierda) - len(self.derecha))

    def contenido(self):
        return list(reversed(self.izquierda)) + list(self.derecha)

    def _mudanza_hacia_izquierda(self):
        if self.ingenua:
            return self._volcar(self.derecha, self.izquierda)
        return self._repartir_hacia_izquierda()

    def _mudanza_hacia_derecha(self):
        if self.ingenua:
            return self._volcar(self.izquierda, self.derecha)
        return self._repartir_hacia_derecha()

    def _volcar(self, origen, destino):
        costo = 0
        while origen:
            destino.append(origen.pop())
            costo += 2
        return costo

    def _repartir_hacia_izquierda(self):
        k = len(self.derecha)
        if k == 0:
            return 0
        costo = self._volcar(self.derecha, self.izquierda)
        if k == 1:
            return costo
        mitad_izquierda = (k + 1) // 2
        auxiliar = []
        for _ in range(mitad_izquierda):
            auxiliar.append(self.izquierda.pop())
            costo += 2
        while self.izquierda:
            self.derecha.append(self.izquierda.pop())
            costo += 2
        while auxiliar:
            self.izquierda.append(auxiliar.pop())
            costo += 2
        return costo

    def _repartir_hacia_derecha(self):
        k = len(self.izquierda)
        if k == 0:
            return 0
        costo = self._volcar(self.izquierda, self.derecha)
        if k == 1:
            return costo
        mitad_derecha = (k + 1) // 2
        auxiliar = []
        for _ in range(mitad_derecha):
            auxiliar.append(self.derecha.pop())
            costo += 2
        while self.derecha:
            self.izquierda.append(self.derecha.pop())
            costo += 2
        while auxiliar:
            self.derecha.append(auxiliar.pop())
            costo += 2
        return costo


def comprobar_contra_deque():
    """Compara la cola doble con collections.deque en una secuencia mezclada."""
    cola = ColaDoble()
    referencia = deque()
    valor = 0
    for i in range(5000):
        if not referencia or i % 5 == 0:
            cola.insertar_izquierda(valor)
            referencia.appendleft(valor)
            valor += 1
        elif i % 5 == 1:
            cola.insertar_derecha(valor)
            referencia.append(valor)
            valor += 1
        elif i % 5 == 2:
            cola.sacar_izquierda()
            referencia.popleft()
        elif i % 5 == 3:
            cola.sacar_derecha()
            referencia.pop()
        else:
            cola.insertar_derecha(valor)
            referencia.append(valor)
            valor += 1
        assert cola.contenido() == list(referencia)


def comprobar_potencial():
    cola = ColaDoble()
    for x in range(200):
        cola.insertar_derecha(x)
    peor = 0
    for i in range(20_000):
        antes = cola.potencial()
        if i % 2 == 0:
            costo = cola.sacar_izquierda()
        else:
            costo = cola.sacar_derecha()
        amortizado = costo + cola.potencial() - antes
        peor = max(peor, amortizado)
        assert cola.potencial() >= 0
        assert amortizado <= 9

        antes = cola.potencial()
        if i % 2 == 0:
            costo = cola.insertar_derecha(i)
        else:
            costo = cola.insertar_izquierda(i)
        amortizado = costo + cola.potencial() - antes
        peor = max(peor, amortizado)
        assert cola.potencial() >= 0
        assert amortizado <= 9
    return peor


def secuencia_alternada(ingenua, n=1000, vueltas=50_000):
    """Llena n elementos y alterna extracciones por los dos extremos.

    Después de sacar por un extremo se vuelve a insertar por ese mismo
    extremo, para que el tamaño se quede en n y la mudanza ingenua tenga
    que volcar otra vez en la extracción siguiente.
    """
    cola = ColaDoble(ingenua=ingenua)
    reales = []
    for x in range(n):
        reales.append(cola.insertar_derecha(x))
    for _ in range(vueltas):
        x = cola.contenido()[0]
        reales.append(cola.sacar_izquierda())
        reales.append(cola.insertar_izquierda(x))
        y = cola.contenido()[-1]
        reales.append(cola.sacar_derecha())
        reales.append(cola.insertar_derecha(y))
        assert len(cola.contenido()) == n
    return reales


def resumen(reales):
    return {
        "operaciones": len(reales),
        "mas_cara": max(reales),
        "promedio": sum(reales) / len(reales),
    }


if __name__ == "__main__":
    comprobar_contra_deque()
    print("contenido igual al de deque: sí")
    peor = comprobar_potencial()
    print(f"peor costo amortizado visto: {peor}")

    print("mudanza  operaciones  la más cara  promedio")
    for ingenua, nombre in ((False, "mitad"), (True, "ingenua")):
        datos = resumen(secuencia_alternada(ingenua))
        print(
            f"{nombre:7s}  {datos['operaciones']:12d}  "
            f"{datos['mas_cara']:11d}  {datos['promedio']:.2f}"
        )

    print("n  promedio mitad  promedio ingenua")
    for n in (100, 200, 400, 800):
        mitad = resumen(secuencia_alternada(False, n=n, vueltas=2000))
        ingenua = resumen(secuencia_alternada(True, n=n, vueltas=2000))
        print(f"{n:3d}  {mitad['promedio']:14.2f}  {ingenua['promedio']:16.2f}")
