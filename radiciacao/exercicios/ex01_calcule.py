"""
Exercicio 1 — Radiciacao
Calcule: √144, ³√125, ⁴√16 e √(9/25).
"""

import math

print("=" * 60)
print("  Exercicio 1: Calcule")
print("=" * 60)

# √144
r1 = math.sqrt(144)
print(f"\n  √144 = {r1:.0f}")
print(f"    Pois 12^2 = 12 x 12 = {12**2}")

# ³√125
r2 = 125 ** (1/3)
print(f"\n  ³√125 = {r2:.0f}")
print(f"    Pois 5^3 = 5 x 5 x 5 = {5**3}")

# ⁴√16
r3 = 16 ** (1/4)
print(f"\n  ⁴√16 = {r3:.0f}")
print(f"    Pois 2^4 = 2 x 2 x 2 x 2 = {2**4}")

# √(9/25)
r4 = math.sqrt(9/25)
print(f"\n  √(9/25) = √9 / √25 = 3/5 = {r4}")
print(f"    Pela propriedade do quociente de radicais:")
print(f"    √(a/b) = √a / √b")
