"""
Resolucao Diferencial de Problemas — CESUPA
Tema: Conjuntos Numericos (N, Z, Q, Irracionais, R)

Este script demonstra como identificar e classificar numeros
nos diferentes conjuntos numericos usando Python.
"""

import math
from fractions import Fraction

# =====================================================================
# 1. TIPOS NUMERICOS EM PYTHON E SUA RELACAO COM CONJUNTOS
# =====================================================================

print("=" * 60)
print("  CONJUNTOS NUMERICOS EM PYTHON")
print("=" * 60)

# --- Naturais (N): numeros de contagem 0, 1, 2, 3, ... ---
print("\n--- Naturais (N) ---")
naturais = [0, 1, 2, 3, 10, 100]
for n in naturais:
    print(f"  {n} pertence a N (tipo: {type(n).__name__})")

# Em Python, naturais sao representados por int >= 0
# Uso tipico: indices de array, contadores de laco for
print("\n  Uso pratico — contagem com for:")
for i in range(5):
    print(f"    indice {i}")

# --- Inteiros (Z): ..., -3, -2, -1, 0, 1, 2, 3, ... ---
print("\n--- Inteiros (Z) ---")
inteiros = [-7, -3, -1, 0, 1, 5, 42]
for z in inteiros:
    eh_natural = z >= 0
    print(f"  {z:>4} pertence a Z | pertence a N? {eh_natural}")

# Divisao inteira em Python: operador //
print("\n  Divisao inteira (//): 7 // 2 =", 7 // 2)
print("  Resto da divisao (%): 7 % 2  =", 7 % 2)

# --- Racionais (Q): fracoes p/q, decimais exatos, dizimas periodicas ---
print("\n--- Racionais (Q) ---")

# Usando a classe Fraction para precisao exata
f1 = Fraction(1, 3)
f2 = Fraction(3, 4)
f3 = Fraction(7, 5)

print(f"  1/3 = {f1} = {float(f1):.10f}  (dizima periodica)")
print(f"  3/4 = {f2} = {float(f2)}  (decimal exato)")
print(f"  7/5 = {f3} = {float(f3)}  (decimal exato)")

# Problema classico de ponto flutuante
print("\n  Problema de precisao com float:")
print(f"    0.1 + 0.2 = {0.1 + 0.2}  (impreciso!)")
print(f"    Fraction: {Fraction(1,10) + Fraction(2,10)} = {float(Fraction(1,10) + Fraction(2,10))}  (exato!)")

# --- Irracionais: nao podem ser escritos como p/q ---
print("\n--- Irracionais ---")
print(f"  pi    = {math.pi:.15f}...")
print(f"  e     = {math.e:.15f}...")
print(f"  sqrt2 = {math.sqrt(2):.15f}...")
print(f"  phi   = {(1 + math.sqrt(5)) / 2:.15f}...  (numero de ouro)")

# --- Reais (R): uniao de racionais e irracionais ---
print("\n--- Reais (R) = Racionais U Irracionais ---")
print("  Em Python, float aproxima os reais (IEEE 754)")
print(f"  Maior float:  {float('inf')} (infinito)")
print(f"  Menor float: {float('-inf')}")


# =====================================================================
# 2. FUNCAO: CLASSIFICAR UM NUMERO NOS CONJUNTOS
# =====================================================================

print("\n" + "=" * 60)
print("  CLASSIFICADOR DE CONJUNTOS NUMERICOS")
print("=" * 60)


def classificar_numero(n):
    """
    Classifica um numero nos conjuntos N, Z, Q, Irracional e R.
    Retorna um dicionario com a classificacao.
    """
    conjuntos = {
        "N (Naturais)": False,
        "Z (Inteiros)": False,
        "Q (Racionais)": False,
        "Irracional": False,
        "R (Reais)": False,
    }

    # Todo numero finito e real
    if isinstance(n, (int, float)) and math.isfinite(n):
        conjuntos["R (Reais)"] = True

    # Verifica se e inteiro
    if isinstance(n, int) or (isinstance(n, float) and n == int(n) and math.isfinite(n)):
        conjuntos["Z (Inteiros)"] = True
        conjuntos["Q (Racionais)"] = True
        valor_int = int(n)
        # Naturais: inteiros >= 0
        if valor_int >= 0:
            conjuntos["N (Naturais)"] = True
    elif isinstance(n, float) and math.isfinite(n):
        # Tenta representar como fracao para checar racionalidade
        frac = Fraction(n).limit_denominator(10**6)
        # Se a fracao reconvertida para float e proxima do valor original
        if abs(float(frac) - n) < 1e-10:
            conjuntos["Q (Racionais)"] = True
        else:
            conjuntos["Irracional"] = True

    return conjuntos


# Testando com diversos numeros
numeros_teste = [3, -7, 0, 0.5, 1/3, math.sqrt(3), math.pi, 2.5, -4.0]

for num in numeros_teste:
    resultado = classificar_numero(num)
    pertence = [k for k, v in resultado.items() if v]
    print(f"\n  {num}")
    print(f"    Pertence a: {', '.join(pertence)}")


# =====================================================================
# 3. PROPRIEDADES DOS NUMEROS REAIS (VERIFICACAO COMPUTACIONAL)
# =====================================================================

print("\n" + "=" * 60)
print("  PROPRIEDADES DOS NUMEROS REAIS")
print("=" * 60)

a, b, c = 5, 3, 7

# Comutativa
print(f"\n  Comutativa da adicao:       {a} + {b} = {a+b}  |  {b} + {a} = {b+a}  |  Igual? {a+b == b+a}")
print(f"  Comutativa da multiplicacao: {a} * {b} = {a*b}  |  {b} * {a} = {b*a}  |  Igual? {a*b == b*a}")

# Associativa
print(f"\n  Associativa da adicao:       ({a}+{b})+{c} = {(a+b)+c}  |  {a}+({b}+{c}) = {a+(b+c)}  |  Igual? {(a+b)+c == a+(b+c)}")
print(f"  Associativa da multiplicacao: ({a}*{b})*{c} = {(a*b)*c}  |  {a}*({b}*{c}) = {a*(b*c)}  |  Igual? {(a*b)*c == a*(b*c)}")

# Distributiva
print(f"\n  Distributiva: {a}*({b}+{c}) = {a*(b+c)}  |  {a}*{b} + {a}*{c} = {a*b + a*c}  |  Igual? {a*(b+c) == a*b + a*c}")

# Elemento neutro
print(f"\n  Neutro aditivo:         {a} + 0 = {a + 0}")
print(f"  Neutro multiplicativo:  {a} * 1 = {a * 1}")

# Inversos
print(f"\n  Inverso aditivo:         {a} + ({-a}) = {a + (-a)}")
print(f"  Inverso multiplicativo:  {a} * (1/{a}) = {a * (1/a)}")


# =====================================================================
# 4. HIERARQUIA DOS CONJUNTOS (N c Z c Q c R)
# =====================================================================

print("\n" + "=" * 60)
print("  HIERARQUIA: N c Z c Q c R")
print("=" * 60)

print("""
  Todo Natural e Inteiro:      3 in N => 3 in Z   ✓
  Todo Inteiro e Racional:    -5 in Z => -5 in Q  ✓
  Todo Racional e Real:      1/3 in Q => 1/3 in R ✓
  Irracionais sao Reais:      pi in I => pi in R  ✓
  Irracionais NAO sao Racionais: pi NOT in Q      ✓
""")

# Demonstracao: pertinencia inclusiva
numero = 4
print(f"  Numero: {numero}")
print(f"    E Natural?    {numero >= 0 and isinstance(numero, int)}")
print(f"    E Inteiro?    {isinstance(numero, int)}")
print(f"    E Racional?   True (todo inteiro e racional: {numero}/1)")
print(f"    E Real?       True (todo racional e real)")

print("\n" + "=" * 60)
print("  Fim do script — Conjuntos Numericos")
print("=" * 60)
