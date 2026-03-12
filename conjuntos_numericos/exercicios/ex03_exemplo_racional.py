"""
Exercicio 3 — Conjuntos Numericos
De um exemplo de numero que pertenca a Q mas nao a Z.
Explique por que.
"""

from fractions import Fraction

print("=" * 60)
print("  Exercicio 3: Numero Racional que nao e Inteiro")
print("=" * 60)
print()
print("  Exemplo: 3/4 (ou 0.75)")
print()
print("  Explicacao:")
print("  3/4 e racional porque pode ser escrito como fracao p/q")
print("  onde p = 3 e q = 4, ambos inteiros e q != 0.")
print()
print("  Porem, 3/4 = 0.75, que nao e um numero inteiro")
print("  (nao pertence a {..., -1, 0, 1, 2, ...}).")

# Outros exemplos
print()
print("  Outros exemplos de numeros em Q mas fora de Z:")

exemplos = [
    Fraction(1, 2),
    Fraction(3, 4),
    Fraction(7, 5),
    Fraction(1, 3),
]

for f in exemplos:
    eh_inteiro = float(f) == int(float(f))
    print(f"    {f} = {float(f):.6f}  |  E inteiro? {eh_inteiro}")
