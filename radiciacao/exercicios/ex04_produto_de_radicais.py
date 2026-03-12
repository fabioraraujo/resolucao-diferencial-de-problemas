"""
Exercicio 4 — Radiciacao
Determine se √8 · √2 = √16. Mostre o desenvolvimento.
"""

import math

print("=" * 60)
print("  Exercicio 4: √8 · √2 = √16 ?")
print("=" * 60)
print()
print("  Desenvolvimento:")
print()
print("  Pela propriedade do produto de radicais:")
print("    √a · √b = √(a · b)")
print()
print("  Aplicando:")
print("    √8 · √2 = √(8 x 2) = √16 = 4")
print()
print("  Passo a passo numerico:")
print(f"    √8      = {math.sqrt(8):.6f}")
print(f"    √2      = {math.sqrt(2):.6f}")
print(f"    √8 · √2 = {math.sqrt(8) * math.sqrt(2):.6f}")
print(f"    √16     = {math.sqrt(16):.6f}")
print(f"    √(8x2)  = {math.sqrt(8 * 2):.6f}")
print()
resultado = math.isclose(math.sqrt(8) * math.sqrt(2), math.sqrt(16))
print(f"  Resposta: SIM, √8 · √2 = √16 = 4")
print(f"  Verificacao: {resultado}")
