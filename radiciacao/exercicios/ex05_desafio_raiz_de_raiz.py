"""
Exercicio 5 (Desafio) — Radiciacao
Calcule √(√81). Qual e o resultado?
A que conjunto numerico ele pertence?
"""

import math

print("=" * 60)
print("  Exercicio 5 (Desafio): √(√81)")
print("=" * 60)
print()
print("  Passo 1: Calcular a raiz interna")
print(f"    √81 = {math.sqrt(81):.0f}")
print()
print("  Passo 2: Calcular a raiz externa")
print(f"    √(√81) = √9 = {math.sqrt(math.sqrt(81)):.0f}")
print()
print("  Forma alternativa usando expoentes:")
print("    √(√81) = (81^(1/2))^(1/2)")
print("           = 81^(1/4)")
print("           = ⁴√81")
print(f"    81^(1/4) = {81 ** (1/4):.0f}")

resultado = int(math.sqrt(math.sqrt(81)))

print()
print(f"  Resultado: {resultado}")
print()
print(f"  Conjunto numerico:")
print(f"    {resultado} >= 0 e inteiro => pertence a N")
print(f"    Pertence a N => tambem pertence a Z, Q e R")
print(f"    Classificacao completa: N, Z, Q, R")
