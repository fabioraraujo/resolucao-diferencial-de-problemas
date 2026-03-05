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
# Em Python: a raiz n-esima de x e  x ** (1/n)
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
# n√(a * b) = n√a * n√b
print("\n--- Propriedade 1: Produto de radicais ---")
print("  n√(a*b) = n√a * n√b")
a, b = 4, 9
print(f"  sqrt({a}*{b}) = sqrt({a*b}) = {math.sqrt(a*b)}")
print(f"  sqrt({a}) * sqrt({b}) = {math.sqrt(a)} * {math.sqrt(b)} = {math.sqrt(a) * math.sqrt(b)}")
print(f"  Iguais? {math.isclose(math.sqrt(a*b), math.sqrt(a) * math.sqrt(b))}")

# Propriedade 2: Quociente de radicais
# n√(a/b) = n√a / n√b, b != 0
print("\n--- Propriedade 2: Quociente de radicais ---")
print("  n√(a/b) = n√a / n√b,  b != 0")
a, b = 16, 4
print(f"  sqrt({a}/{b}) = sqrt({a/b:.0f}) = {math.sqrt(a/b)}")
print(f"  sqrt({a}) / sqrt({b}) = {math.sqrt(a)} / {math.sqrt(b)} = {math.sqrt(a) / math.sqrt(b)}")
print(f"  Iguais? {math.isclose(math.sqrt(a/b), math.sqrt(a) / math.sqrt(b))}")

# Propriedade 3: Potencia de radical
# (n√a)^m = n√(a^m) = a^(m/n)
print("\n--- Propriedade 3: Potencia de radical ---")
print("  (n√a)^m = a^(m/n)")
a, n, m = 3, 2, 4
resultado1 = math.sqrt(a) ** m
resultado2 = a ** (m / n)
print(f"  (sqrt({a}))^{m} = {resultado1:.4f}")
print(f"  {a}^({m}/{n})    = {resultado2:.4f}")
print(f"  Iguais? {math.isclose(resultado1, resultado2)}")


# =====================================================================
# 3. EXEMPLOS PRATICOS (EXERCICIOS RESOLVIDOS)
# =====================================================================

print("\n" + "=" * 60)
print("  EXERCICIOS RESOLVIDOS")
print("=" * 60)

# Exercicio 1: Calcular raizes
print("\n--- Exercicio 1: Calcule ---")
print(f"  sqrt(144)  = {math.sqrt(144)}")
print(f"  3√125      = {125 ** (1/3):.4f}")
print(f"  4√16       = {16 ** (1/4):.4f}")
print(f"  sqrt(9/25) = {math.sqrt(9/25)}")

# Exercicio 2: Simplificar radicais
print("\n--- Exercicio 2: Simplifique ---")
# sqrt(50) = sqrt(25 * 2) = 5 * sqrt(2)
print(f"  sqrt(50) = {math.sqrt(50):.6f}")
print(f"  5 * sqrt(2) = {5 * math.sqrt(2):.6f}")
print(f"  Iguais? {math.isclose(math.sqrt(50), 5 * math.sqrt(2))}")

# sqrt(72) = sqrt(36 * 2) = 6 * sqrt(2)
print(f"\n  sqrt(72) = {math.sqrt(72):.6f}")
print(f"  6 * sqrt(2) = {6 * math.sqrt(2):.6f}")
print(f"  Iguais? {math.isclose(math.sqrt(72), 6 * math.sqrt(2))}")

# sqrt(3 * sqrt(3)) — raiz composta
print(f"\n  sqrt(3 * sqrt(3)) = {math.sqrt(3 * math.sqrt(3)):.6f}")
print(f"  3^(3/4)           = {3 ** (3/4):.6f}")

# Exercicio 3: Reescrever como potencia fracionaria
print("\n--- Exercicio 3: Reescrever como potencia ---")
print(f"  sqrt(7) = 7^(1/2) = {7 ** 0.5:.6f}")
print(f"  3√(5^2) = 5^(2/3) = {5 ** (2/3):.6f}")
print(f"  5√(2^3) = 2^(3/5) = {2 ** (3/5):.6f}")

# Exercicio 4: Verificar igualdade sqrt(8) * sqrt(2) = sqrt(16)
print("\n--- Exercicio 4: sqrt(8) * sqrt(2) = sqrt(16)? ---")
lado_esq = math.sqrt(8) * math.sqrt(2)
lado_dir = math.sqrt(16)
print(f"  sqrt(8) * sqrt(2) = {lado_esq}")
print(f"  sqrt(16)          = {lado_dir}")
print(f"  Iguais? {math.isclose(lado_esq, lado_dir)}")

# Exercicio 5 (Desafio): sqrt(sqrt(81))
print("\n--- Exercicio 5 (Desafio): sqrt(sqrt(81)) ---")
resultado = math.sqrt(math.sqrt(81))
print(f"  sqrt(sqrt(81)) = sqrt(9) = {resultado}")
print(f"  Equivale a 81^(1/4) = {81 ** 0.25}")
print(f"  Resultado = {resultado:.1f} => pertence a N, Z, Q e R")


# =====================================================================
# 4. FUNCAO GENERICA PARA RAIZ N-ESIMA
# =====================================================================

print("\n" + "=" * 60)
print("  FUNCAO: RAIZ N-ESIMA")
print("=" * 60)


def raiz_nesima(radicando, indice=2):
    """
    Calcula a raiz n-esima de um numero.

    Parametros:
        radicando: numero de dentro da raiz (a)
        indice: indice da raiz (n), padrao = 2 (raiz quadrada)

    Retorna:
        O valor da raiz n-esima.

    Atencao: raizes de indice par de numeros negativos
    nao pertencem aos Reais!
    """
    if radicando < 0 and indice % 2 == 0:
        raise ValueError(
            f"Raiz de indice par ({indice}) de numero negativo ({radicando}) "
            "nao pertence aos Reais!"
        )

    if radicando < 0:
        # Raiz de indice impar de negativo: resultado negativo
        return -((-radicando) ** (1 / indice))

    return radicando ** (1 / indice)


# Testando a funcao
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

# Teste com raiz de indice par de negativo
print()
try:
    raiz_nesima(-4, 2)
except ValueError as e:
    print(f"  ERRO esperado: {e}")

print("\n" + "=" * 60)
print("  Fim do script — Radiciacao")
print("=" * 60)
