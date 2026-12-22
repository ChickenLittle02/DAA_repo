# Ejercicio 10

## Enunciado

Escribe un verificador de estabilidad que cueste \(O(n^2)\), usando tablas de rango como las de `gale_shapley`, y compruébalo contra `pares_bloqueantes` de la sección 8. Después planta en una copia de `gale_shapley` este error: `rango[b]` se toma como copia de `pref_b[b]`, sin invertir la lista. Corre las dos versiones sobre 10 000 instancias aleatorias para cada \(n \in \{2, 3, 5, 10\}\) y cuenta en cuántas el verificador atrapa a la versión con error. Explica lo que ves para cada \(n\), y di qué instancias tendría que incluir una batería de pruebas que quiera atraparlo siempre.

## Respuesta

El verificador arma primero las tablas de rango de los dos lados, y la pareja de cada receptor. Después mira los \(n^2\) pares \((a, b)\). Un par bloquea cuando \(b\) no es la pareja de \(a\), \(a\) prefiere \(b\) a su pareja y \(b\) prefiere \(a\) a la suya. Cada una de esas preguntas se contesta mirando un número de la tabla, en tiempo constante. Por eso el verificador cuesta \(O(n^2)\). El script está en `ejercicio-10.py`. Recibe las listas y un emparejamiento, dice si es estable, corre Gale-Shapley con y sin el error, y cuenta en cuántas instancias el verificador atrapa a la versión con error.

Lo comprobé contra `pares_bloqueantes` de la sección 8. En 200 emparejamientos al azar y en el resultado de Gale-Shapley, para cada \(n \in \{2, 3, 5, 10\}\), los dos dijeron lo mismo: no hubo ninguna diferencia.

Después planté el error: `rango[b]` queda como copia de `pref_b[b]`, sin invertir la lista. Corrí las dos versiones sobre 10 000 instancias aleatorias para cada \(n\). El verificador atrapa a la versión con error cuando el emparejamiento que devuelve es inestable. Las cuentas fueron estas:

| \(n\) | atrapadas | distintas del Gale-Shapley correcto |
|---:|---:|---:|
| \(2\) | \(0\) | \(0\) |
| \(3\) | \(2569\) | \(2569\) |
| \(5\) | \(7246\) | \(7286\) |
| \(10\) | \(9850\) | \(9855\) |

Para \(n = 2\) el verificador no atrapa nada. Con dos personas de cada lado, una lista es \([0, 1]\) o \([1, 0]\). Invertir \([0, 1]\) deja \([0, 1]\). Invertir \([1, 0]\) deja \([1, 0]\): el \(1\) quedó primero, así que su rango es \(0\), y el \(0\) quedó segundo, así que su rango es \(1\). La copia y la lista invertida coinciden. El error no cambia ninguna comparación. Lo enumeré: de las \(16\) instancias de \(n = 2\), ninguna sale inestable, y en las 10 000 al azar tampoco.

Para \(n = 3\) ya hay listas que no coinciden con su inversa. Por ejemplo, \([1, 2, 0]\) invertida es \([2, 0, 1]\). El error cambia comparaciones, y en \(2569\) de las 10 000 instancias el resultado sale inestable. En esas mismas \(2569\) el emparejamiento también es distinto del de Gale-Shapley correcto.

Para \(n = 5\) el verificador atrapa \(7246\) de 10 000. En \(7286\) el emparejamiento es distinto del correcto. Hay \(40\) instancias en las que el error cambia el resultado y, aun así, el emparejamiento nuevo sigue estable. El verificador solo atrapa cuando aparece una pareja bloqueante.

Para \(n = 10\) el verificador atrapa \(9850\) de 10 000. Casi siempre el error se nota. Quedan unas pocas instancias en las que el resultado sale distinto y estable, y otras en las que el error no llega a cambiar el emparejamiento.

Una batería que quiera atrapar el error siempre no puede quedarse en \(n = 2\): ahí el error no se ve. Tampoco alcanza una tanda chica al azar de \(n = 3\), porque en esa fila solo falla alrededor de una de cada cuatro. Tiene que incluir instancias con \(n \ge 3\) en las que alguna lista de receptor no coincida con su inversa, y en las que la comparación equivocada deje una pareja bloqueante. Una de esas es esta: los tres proponentes tienen la lista \(b_1, b_2, b_3\), y los receptores tienen \(a_1, a_2, a_3\); \(a_2, a_3, a_1\); y \(a_1, a_2, a_3\). Gale-Shapley correcto devuelve \(a_1b_1\), \(a_2b_2\), \(a_3b_3\). Con el error devuelve \(a_1b_1\), \(a_2b_3\), \(a_3b_2\), y \(a_2\) con \(b_2\) bloquean ese emparejamiento.
