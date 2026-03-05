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

# Propriedade 1: Produto de mesma base — a^m * a^n = a^(m+n)
print("\n--- Prop. 1: Produto de mesma base ---")
print(f"  a^m * a^n = a^(m+n)")
print(f"  {a}^{m} * {a}^{n} = {a**m} * {a**n} = {a**m * a**n}")
print(f"  {a}^({m}+{n}) = {a}^{m+n} = {a**(m+n)}")
print(f"  Iguais? {a**m * a**n == a**(m+n)}")

# Propriedade 2: Quociente de mesma base — a^m / a^n = a^(m-n)
print("\n--- Prop. 2: Quociente de mesma base ---")
print(f"  a^m / a^n = a^(m-n)")
m2, n2 = 5, 2
print(f"  {a}^{m2} / {a}^{n2} = {a**m2} / {a**n2} = {a**m2 / a**n2:.0f}")
print(f"  {a}^({m2}-{n2}) = {a}^{m2-n2} = {a**(m2-n2)}")
print(f"  Iguais? {a**m2 / a**n2 == a**(m2-n2)}")

# Propriedade 3: Potencia de potencia — (a^m)^n = a^(m*n)
print("\n--- Prop. 3: Potencia de potencia ---")
print(f"  (a^m)^n = a^(m*n)")
print(f"  ({a}^{m})^{n} = {(a**m)**n}")
print(f"  {a}^({m}*{n}) = {a}^{m*n} = {a**(m*n)}")
print(f"  Iguais? {(a**m)**n == a**(m*n)}")

# Propriedade 4: Potencia de produto — (a*b)^n = a^n * b^n
print("\n--- Prop. 4: Potencia de produto ---")
print(f"  (a*b)^n = a^n * b^n")
b_val = 2
print(f"  ({a}*{b_val})^{n} = {(a*b_val)**n}")
print(f"  {a}^{n} * {b_val}^{n} = {a**n} * {b_val**n} = {a**n * b_val**n}")
print(f"  Iguais? {(a*b_val)**n == a**n * b_val**n}")


# =====================================================================
# 3. EXERCICIOS RESOLVIDOS
# =====================================================================

print("\n" + "=" * 60)
print("  EXERCICIOS RESOLVIDOS")
print("=" * 60)

# Exercicio 1: Simplifique (2^3)^2
print("\n--- Simplifique (2^3)^2 ---")
print(f"  Passo 1: Aplicar (a^m)^n = a^(m*n)")
print(f"  Passo 2: (2^3)^2 = 2^(3*2) = 2^6")
print(f"  Passo 3: 2^6 = {2**6}")
print(f"  Python:  (2**3)**2 = {(2**3)**2}")

# Exercicio 2: Calcule 5^0 e 2^(-3)
print("\n--- Calcule 5^0 e 2^(-3) ---")
print(f"  5^0  = {5**0}  (qualquer base != 0 elevada a 0 e 1)")
print(f"  2^-3 = 1/2^3 = 1/{2**3} = {2**-3}")

# Exercicio 3: Simplifique (3^2 * 3^3) / 3^4
print("\n--- Simplifique (3^2 * 3^3) / 3^4 ---")
print(f"  Passo 1: 3^2 * 3^3 = 3^(2+3) = 3^5 = {3**5}")
print(f"  Passo 2: 3^5 / 3^4 = 3^(5-4) = 3^1 = {3**1}")
print(f"  Python:  (3**2 * 3**3) / 3**4 = {(3**2 * 3**3) / 3**4:.0f}")


# =====================================================================
# 4. EXERCICIOS PROPOSTOS (COM RESOLUCAO)
# =====================================================================

print("\n" + "=" * 60)
print("  EXERCICIOS PROPOSTOS — RESOLUCAO")
print("=" * 60)

# Exercicio 1: Calcule 2^8, 3^4, 10^5 e (-2)^3
print("\n--- Exercicio 1: Calcule ---")
calculos = [(2, 8), (3, 4), (10, 5), (-2, 3)]
for base, exp in calculos:
    print(f"  ({base})^{exp} = {base**exp}")

# Exercicio 2: Simplifique (5^3 * 5^2) / 5^4  e  (2^4)^3 / 2^6
print("\n--- Exercicio 2: Simplifique ---")
r1 = (5**3 * 5**2) / 5**4
print(f"  (5^3 * 5^2) / 5^4 = 5^(3+2-4) = 5^1 = {r1:.0f}")
r2 = (2**4)**3 / 2**6
print(f"  (2^4)^3 / 2^6 = 2^(4*3) / 2^6 = 2^12 / 2^6 = 2^6 = {r2:.0f}")

# Exercicio 3: Verdadeiro ou Falso — (-3)^2 = -9?
print("\n--- Exercicio 3: (-3)^2 = -9? ---")
print(f"  (-3)^2 = (-3) * (-3) = {(-3)**2}")
print(f"  FALSO! (-3)^2 = 9, nao -9.")
print(f"  Atencao: (-3)^2 = 9, mas -3^2 = -(3^2) = -{3**2}")

# Exercicio 4: Notacao Cientifica
print("\n--- Exercicio 4: Notacao Cientifica ---")
n1 = 0.00045
n2 = 3_200_000
print(f"  {n1} = {n1:.1e}  =>  4.5 x 10^(-4)")
print(f"  {n2} = {n2:.1e}  =>  3.2 x 10^6")

# Exercicio 5 (Desafio): Simplifique (a^3 * b^2)^2 / (a^2 * b)^3
print("\n--- Exercicio 5 (Desafio) ---")
print("  (a^3 * b^2)^2 / (a^2 * b)^3")
print("  = a^(3*2) * b^(2*2) / (a^(2*3) * b^(1*3))")
print("  = a^6 * b^4 / (a^6 * b^3)")
print("  = a^(6-6) * b^(4-3)")
print("  = a^0 * b^1")
print("  = 1 * b = b")
# Verificacao numerica
a_val, b_val = 3, 5
numerador = (a_val**3 * b_val**2)**2
denominador = (a_val**2 * b_val)**3
print(f"\n  Verificacao com a={a_val}, b={b_val}:")
print(f"  Numerador:   {numerador}")
print(f"  Denominador: {denominador}")
print(f"  Resultado:   {numerador / denominador:.0f}  (= b = {b_val})")


# =====================================================================
# 5. APLICACAO: COMPLEXIDADE DE ALGORITMOS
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

# Comparacao de crescimento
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
