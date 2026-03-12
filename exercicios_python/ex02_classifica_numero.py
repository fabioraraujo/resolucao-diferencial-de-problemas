"""
Exercicio 2 — Python
Crie uma funcao classifica_numero(n) que receba um numero
e imprima a quais conjuntos (N, Z, Q, R) ele pertence.
"""

import math
from fractions import Fraction

print("=" * 60)
print("  Exercicio 2: Funcao classifica_numero(n)")
print("=" * 60)
print()


def classifica_numero(n):
    """
    Recebe um numero e imprime a quais conjuntos (N, Z, Q, R) ele pertence.
    """
    conjuntos = []

    if not (isinstance(n, (int, float)) and (isinstance(n, int) or math.isfinite(n))):
        print(f"  {n} nao e um numero real finito.")
        return

    conjuntos.append("R")

    eh_inteiro = isinstance(n, int) or (isinstance(n, float) and n == int(n))

    if eh_inteiro:
        conjuntos.append("Z")
        conjuntos.append("Q")
        if int(n) >= 0:
            conjuntos.append("N")
    else:
        frac = Fraction(n).limit_denominator(10**6)
        if abs(float(frac) - n) < 1e-10:
            conjuntos.append("Q")
        else:
            conjuntos.append("Irracional")

    ordem = {"N": 0, "Z": 1, "Q": 2, "Irracional": 3, "R": 4}
    conjuntos.sort(key=lambda c: ordem.get(c, 5))

    print(f"  {n} pertence a: {', '.join(conjuntos)}")


# Testes
classifica_numero(7)
classifica_numero(-3)
classifica_numero(0)
classifica_numero(0.75)
classifica_numero(1/3)
classifica_numero(math.pi)
classifica_numero(math.sqrt(2))
classifica_numero(-4.0)
