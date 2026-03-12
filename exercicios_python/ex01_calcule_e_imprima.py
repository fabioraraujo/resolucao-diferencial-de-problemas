"""
Exercicio 1 — Python
Escreva um programa que calcule e imprima: 2^10, √256, ³√343 e 5^-2.
"""

import math

print("=" * 60)
print("  Exercicio 1: Calcule e imprima")
print("=" * 60)
print()

# 2^10
print(f"  2^10   = {2**10}")

# √256
print(f"  √256   = {math.sqrt(256):.0f}")

# ³√343
print(f"  ³√343  = {343 ** (1/3):.0f}")

# 5^-2
print(f"  5^(-2) = {5**-2}")
