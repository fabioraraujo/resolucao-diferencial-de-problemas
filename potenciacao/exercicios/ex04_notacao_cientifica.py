"""
Exercicio 4 — Potenciacao
Expresse em notacao cientifica: 0,00045 e 3.200.000.
"""

print("=" * 60)
print("  Exercicio 4: Notacao Cientifica")
print("=" * 60)

# 0,00045
n1 = 0.00045
print(f"\n  a) 0,00045")
print(f"     Mover a virgula 4 casas para a direita:")
print(f"     0,00045 = 4,5 x 10^(-4)")
print(f"     Python: {n1} = {n1:.1e}")

# 3.200.000
n2 = 3_200_000
print(f"\n  b) 3.200.000")
print(f"     Mover a virgula 6 casas para a esquerda:")
print(f"     3.200.000 = 3,2 x 10^6")
print(f"     Python: {n2} = {n2:.1e}")

# Verificacao
print(f"\n  Verificacao:")
print(f"    4.5 x 10^(-4) = {4.5 * 10**(-4)}")
print(f"    3.2 x 10^6    = {3.2 * 10**6:.0f}")
