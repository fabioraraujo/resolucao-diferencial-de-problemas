"""
Exercicio 1 — Potenciacao
Calcule: 2^8, 3^4, 10^5 e (-2)^3.
"""

print("=" * 60)
print("  Exercicio 1: Calcule")
print("=" * 60)

calculos = [
    (2, 8, "2^8 = 2x2x2x2x2x2x2x2"),
    (3, 4, "3^4 = 3x3x3x3"),
    (10, 5, "10^5 = 10x10x10x10x10"),
    (-2, 3, "(-2)^3 = (-2)x(-2)x(-2)"),
]

for base, exp, descricao in calculos:
    resultado = base ** exp
    print(f"\n  {descricao} = {resultado}")
