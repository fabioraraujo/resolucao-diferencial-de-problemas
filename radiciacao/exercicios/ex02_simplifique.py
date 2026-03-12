"""
Exercicio 2 — Radiciacao
Simplifique: √50, √72 e √(3·√3).
"""

import math

print("=" * 60)
print("  Exercicio 2: Simplifique")
print("=" * 60)

# √50 = √(25 x 2) = 5√2
print("\n  a) √50")
print("     = √(25 x 2)")
print("     = √25 x √2")
print("     = 5√2")
print(f"     Verificacao: √50 = {math.sqrt(50):.6f}")
print(f"                  5√2 = {5 * math.sqrt(2):.6f}")
print(f"     Iguais? {math.isclose(math.sqrt(50), 5 * math.sqrt(2))}")

# √72 = √(36 x 2) = 6√2
print("\n  b) √72")
print("     = √(36 x 2)")
print("     = √36 x √2")
print("     = 6√2")
print(f"     Verificacao: √72 = {math.sqrt(72):.6f}")
print(f"                  6√2 = {6 * math.sqrt(2):.6f}")
print(f"     Iguais? {math.isclose(math.sqrt(72), 6 * math.sqrt(2))}")

# √(3·√3) = √(3 x 3^(1/2)) = √(3^(3/2)) = 3^(3/4)
print("\n  c) √(3·√3)")
print("     = √(3 x 3^(1/2))")
print("     = √(3^(3/2))")
print("     = (3^(3/2))^(1/2)")
print("     = 3^(3/4)")
print(f"     Verificacao: √(3·√3) = {math.sqrt(3 * math.sqrt(3)):.6f}")
print(f"                  3^(3/4) = {3 ** (3/4):.6f}")
print(f"     Iguais? {math.isclose(math.sqrt(3 * math.sqrt(3)), 3 ** (3/4))}")
