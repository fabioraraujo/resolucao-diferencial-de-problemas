"""
Resolucao Diferencial de Problemas — CESUPA
Tema: Potenciacao

Este script demonstra o conceito de potenciacao,
suas propriedades e aplicacoes computacionais em Python.
"""

import math

# =====================================================================
# 1. DEFINICAO DE POTENCIACAO
# =====================================================================

print("=" * 60)
print("  POTENCIACAO")
print("=" * 60)

print("""
  Definicao: a^n = a * a * ... * a  (n vezes),  n in N
  'a' e a base, 'n' e o expoente.
  Em Python: operador **
""")

# --- Expoente inteiro positivo ---
print("--- Expoente inteiro positivo ---")
bases_expoentes = [(2, 5), (3, 4), (10, 3), (5, 2), (7, 2)]
for base, exp in bases_expoentes:
    resultado = base ** exp
    multiplicacao = " x ".join([str(base)] * exp)
    print(f"  {base}^{exp} = {multiplicacao} = {resultado}")

# --- Expoente zero ---
print("\n--- Expoente zero: a^0 = 1 (para a != 0) ---")
for base in [1, 5, 7, 100, -3]:
    print(f"  {base:>4}^0 = {base**0}")

# --- Expoente negativo ---
print("\n--- Expoente negativo: a^(-n) = 1/a^n ---")
exemplos_neg = [(2, -1), (2, -3), (5, -2), (10, -4)]
for base, exp in exemplos_neg:
    resultado = base ** exp
    print(f"  {base}^({exp}) = 1/{base}^{abs(exp)} = 1/{base**abs(exp)} = {resultado}")

# --- Expoente fracionario ---
print("\n--- Expoente fracionario: a^(m/n) = n√(a^m) ---")
exemplos_frac = [
    (8, "1/3", 1/3, "3√8"),
    (4, "1/2", 1/2, "√4"),
    (27, "2/3", 2/3, "3√(27^2)"),
    (16, "3/4", 3/4, "4√(16^3)"),
]
for base, exp_str, exp_val, notacao in exemplos_frac:
    resultado = base ** exp_val
    print(f"  {base}^({exp_str}) = {notacao} = {resultado:.4f}")


# =====================================================================
# 2. PROPRIEDADES DA POTENCIACAO
# =====================================================================

print("\n" + "=" * 60)
print("  PROPRIEDADES DA POTENCIACAO")
print("=" * 60)

a, m, n = 3, 2, 4

# Propriedade 1: Produto de mesma base
print("\n--- Prop. 1: Produto de mesma base ---")
print(f"  a^m * a^n = a^(m+n)")
print(f"  {a}^{m} * {a}^{n} = {a**m} * {a**n} = {a**m * a**n}")
print(f"  {a}^({m}+{n}) = {a}^{m+n} = {a**(m+n)}")
print(f"  Iguais? {a**m * a**n == a**(m+n)}")

# Propriedade 2: Quociente de mesma base
print("\n--- Prop. 2: Quociente de mesma base ---")
print(f"  a^m / a^n = a^(m-n)")
m2, n2 = 5, 2
print(f"  {a}^{m2} / {a}^{n2} = {a**m2} / {a**n2} = {a**m2 / a**n2:.0f}")
print(f"  {a}^({m2}-{n2}) = {a}^{m2-n2} = {a**(m2-n2)}")
print(f"  Iguais? {a**m2 / a**n2 == a**(m2-n2)}")

# Propriedade 3: Potencia de potencia
print("\n--- Prop. 3: Potencia de potencia ---")
print(f"  (a^m)^n = a^(m*n)")
print(f"  ({a}^{m})^{n} = {(a**m)**n}")
print(f"  {a}^({m}*{n}) = {a}^{m*n} = {a**(m*n)}")
print(f"  Iguais? {(a**m)**n == a**(m*n)}")

# Propriedade 4: Potencia de produto
print("\n--- Prop. 4: Potencia de produto ---")
print(f"  (a*b)^n = a^n * b^n")
b_val = 2
print(f"  ({a}*{b_val})^{n} = {(a*b_val)**n}")
print(f"  {a}^{n} * {b_val}^{n} = {a**n} * {b_val**n} = {a**n * b_val**n}")
print(f"  Iguais? {(a*b_val)**n == a**n * b_val**n}")


# =====================================================================
# 3. APLICACAO: COMPLEXIDADE DE ALGORITMOS
# =====================================================================

print("\n" + "=" * 60)
print("  APLICACAO: COMPLEXIDADE DE ALGORITMOS")
print("=" * 60)

print("""
  Potenciacao e fundamental para analise de complexidade:
  - O(n^2): algoritmos quadraticos (Bubble Sort, Selection Sort)
  - O(2^n): algoritmos exponenciais (forca bruta, subconjuntos)
  - O(log n): algoritmos logaritmicos (busca binaria)
""")

print("  Comparacao de crescimento para diferentes valores de n:")
print(f"  {'n':>6} | {'n^2':>10} | {'2^n':>15} | {'n*log2(n)':>12}")
print(f"  {'-'*6}-+-{'-'*10}-+-{'-'*15}-+-{'-'*12}")
for n_val in [2, 4, 8, 16, 32]:
    n2 = n_val ** 2
    dois_n = 2 ** n_val
    nlogn = n_val * math.log2(n_val) if n_val > 0 else 0
    print(f"  {n_val:>6} | {n2:>10} | {dois_n:>15,} | {nlogn:>12.1f}")

print("\n" + "=" * 60)
print("  Fim do script — Potenciacao")
print("=" * 60)
