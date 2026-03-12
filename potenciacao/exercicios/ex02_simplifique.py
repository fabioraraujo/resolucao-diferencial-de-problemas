"""
Exercicio 2 — Potenciacao
Simplifique usando as propriedades:
  a) (5^3 · 5^2) / 5^4
  b) (2^4)^3 / 2^6
"""

print("=" * 60)
print("  Exercicio 2: Simplifique")
print("=" * 60)

# a) (5^3 · 5^2) / 5^4
print("\n  a) (5^3 · 5^2) / 5^4")
print("     Passo 1: Produto de mesma base no numerador")
print("       5^3 · 5^2 = 5^(3+2) = 5^5")
print("     Passo 2: Quociente de mesma base")
print("       5^5 / 5^4 = 5^(5-4) = 5^1 = 5")
print(f"     Python: (5**3 * 5**2) / 5**4 = {(5**3 * 5**2) / 5**4:.0f}")

# b) (2^4)^3 / 2^6
print("\n  b) (2^4)^3 / 2^6")
print("     Passo 1: Potencia de potencia no numerador")
print("       (2^4)^3 = 2^(4x3) = 2^12")
print("     Passo 2: Quociente de mesma base")
print("       2^12 / 2^6 = 2^(12-6) = 2^6 = 64")
print(f"     Python: (2**4)**3 / 2**6 = {(2**4)**3 / 2**6:.0f}")
