"""
Resolucao Diferencial de Problemas — CESUPA
Tema: Radiciacao

Este script demonstra o conceito de radiciacao (raizes),
suas propriedades e aplicacoes computacionais em Python.
"""

import math

# =====================================================================
# 1. DEFINICAO DE RADICIACAO
# =====================================================================

print("=" * 60)
print("  RADICIACAO")
print("=" * 60)

print("""
  Definicao: a raiz n-esima de 'a' e o numero 'x' tal que x^n = a.
  Notacao: n√a = x  <=>  x^n = a,  com x >= 0 e a >= 0
""")

# --- Raiz Quadrada (n=2) ---
print("--- Raiz Quadrada (indice 2) ---")
valores_sqrt = [4, 9, 16, 25, 49, 64, 100, 144]
for v in valores_sqrt:
    resultado = math.sqrt(v)
    print(f"  sqrt({v:>3}) = {resultado:.1f}    (pois {resultado:.0f}^2 = {int(resultado)**2})")

# --- Raiz Cubica (n=3) ---
print("\n--- Raiz Cubica (indice 3) ---")
valores_cbrt = [8, 27, 64, 125, 343]
for v in valores_cbrt:
    resultado = round(v ** (1/3))
    print(f"  3√{v:<4} = {resultado}      (pois {resultado}^3 = {resultado**3})")

# --- Raiz n-esima (generalizacao) ---
print("\n--- Raiz n-esima (usando expoente fracionario) ---")
exemplos = [
    (16, 4, "4√16"),
    (32, 5, "5√32"),
    (81, 4, "4√81"),
]
for radicando, indice, notacao in exemplos:
    resultado = radicando ** (1 / indice)
    print(f"  {notacao:<6} = {radicando} ** (1/{indice}) = {resultado:.4f}")


# =====================================================================
# 2. PROPRIEDADES DA RADICIACAO
# =====================================================================

print("\n" + "=" * 60)
print("  PROPRIEDADES DA RADICIACAO")
print("=" * 60)

# Propriedade 1: Produto de radicais
print("\n--- Propriedade 1: Produto de radicais ---")
print("  n√(a*b) = n√a * n√b")
a, b = 4, 9
print(f"  sqrt({a}*{b}) = sqrt({a*b}) = {math.sqrt(a*b)}")
print(f"  sqrt({a}) * sqrt({b}) = {math.sqrt(a)} * {math.sqrt(b)} = {math.sqrt(a) * math.sqrt(b)}")
print(f"  Iguais? {math.isclose(math.sqrt(a*b), math.sqrt(a) * math.sqrt(b))}")

# Propriedade 2: Quociente de radicais
print("\n--- Propriedade 2: Quociente de radicais ---")
print("  n√(a/b) = n√a / n√b,  b != 0")
a, b = 16, 4
print(f"  sqrt({a}/{b}) = sqrt({a/b:.0f}) = {math.sqrt(a/b)}")
print(f"  sqrt({a}) / sqrt({b}) = {math.sqrt(a)} / {math.sqrt(b)} = {math.sqrt(a) / math.sqrt(b)}")
print(f"  Iguais? {math.isclose(math.sqrt(a/b), math.sqrt(a) / math.sqrt(b))}")

# Propriedade 3: Potencia de radical
print("\n--- Propriedade 3: Potencia de radical ---")
print("  (n√a)^m = a^(m/n)")
a, n, m = 3, 2, 4
resultado1 = math.sqrt(a) ** m
resultado2 = a ** (m / n)
print(f"  (sqrt({a}))^{m} = {resultado1:.4f}")
print(f"  {a}^({m}/{n})    = {resultado2:.4f}")
print(f"  Iguais? {math.isclose(resultado1, resultado2)}")


# =====================================================================
# 3. FUNCAO GENERICA PARA RAIZ N-ESIMA
# =====================================================================

print("\n" + "=" * 60)
print("  FUNCAO: RAIZ N-ESIMA")
print("=" * 60)


def raiz_nesima(radicando, indice=2):
    """
    Calcula a raiz n-esima de um numero.
    Raizes de indice par de numeros negativos nao pertencem aos Reais.
    """
    if radicando < 0 and indice % 2 == 0:
        raise ValueError(
            f"Raiz de indice par ({indice}) de numero negativo ({radicando}) "
            "nao pertence aos Reais!"
        )

    if radicando < 0:
        return -((-radicando) ** (1 / indice))

    return radicando ** (1 / indice)


testes = [
    (49, 2),    # sqrt(49) = 7
    (27, 3),    # 3√27 = 3
    (16, 4),    # 4√16 = 2
    (32, 5),    # 5√32 = 2
    (-27, 3),   # 3√(-27) = -3
]

for rad, idx in testes:
    try:
        res = raiz_nesima(rad, idx)
        print(f"  {idx}√({rad:>4}) = {res:.4f}")
    except ValueError as e:
        print(f"  ERRO: {e}")

print()
try:
    raiz_nesima(-4, 2)
except ValueError as e:
    print(f"  ERRO esperado: {e}")

print("\n" + "=" * 60)
print("  Fim do script — Radiciacao")
print("=" * 60)
