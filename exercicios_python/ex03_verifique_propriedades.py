"""
Exercicio 3 — Python
Verifique computacionalmente as propriedades:
  a^m · a^n = a^(m+n)
  (a^m)^n = a^(m·n)
para a=4, m=3, n=2.
"""

print("=" * 60)
print("  Exercicio 3: Verificacao de propriedades")
print("=" * 60)
print()

a, m, n = 4, 3, 2
print(f"  Valores: a={a}, m={m}, n={n}")

# Propriedade 1: a^m * a^n = a^(m+n)
lado_esq = a**m * a**n
lado_dir = a**(m + n)
print(f"\n  Propriedade 1: a^m · a^n = a^(m+n)")
print(f"    {a}^{m} x {a}^{n} = {a**m} x {a**n} = {lado_esq}")
print(f"    {a}^({m}+{n}) = {a}^{m+n} = {lado_dir}")
print(f"    Verificado: {lado_esq == lado_dir}")

# Propriedade 2: (a^m)^n = a^(m*n)
lado_esq = (a**m)**n
lado_dir = a**(m * n)
print(f"\n  Propriedade 2: (a^m)^n = a^(m·n)")
print(f"    ({a}^{m})^{n} = ({a**m})^{n} = {lado_esq}")
print(f"    {a}^({m}x{n}) = {a}^{m*n} = {lado_dir}")
print(f"    Verificado: {lado_esq == lado_dir}")
