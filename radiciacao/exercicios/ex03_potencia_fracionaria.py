"""
Exercicio 3 — Radiciacao
Usando a propriedade ⁿ√a = a^(1/n), reescreva como potencia
de expoente fracionario: √7, ³√5², ⁵√2³.
"""

import math

print("=" * 60)
print("  Exercicio 3: Reescreva como potencia")
print("=" * 60)
print()
print("  Propriedade: ⁿ√a = a^(1/n)  e  ⁿ√(a^m) = a^(m/n)")

# √7 = 7^(1/2)
print(f"\n  a) √7 = 7^(1/2)")
print(f"     Valor: {7 ** (1/2):.6f}")

# ³√(5²) = 5^(2/3)
print(f"\n  b) ³√(5²) = 5^(2/3)")
print(f"     ³√(25) = {25 ** (1/3):.6f}")
print(f"     5^(2/3) = {5 ** (2/3):.6f}")
print(f"     Iguais? {math.isclose(25 ** (1/3), 5 ** (2/3))}")

# ⁵√(2³) = 2^(3/5)
print(f"\n  c) ⁵√(2³) = 2^(3/5)")
print(f"     ⁵√(8) = {8 ** (1/5):.6f}")
print(f"     2^(3/5) = {2 ** (3/5):.6f}")
print(f"     Iguais? {math.isclose(8 ** (1/5), 2 ** (3/5))}")
