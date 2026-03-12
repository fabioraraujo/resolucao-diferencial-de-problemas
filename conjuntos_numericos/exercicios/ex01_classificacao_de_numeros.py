"""
Exercicio 1 — Conjuntos Numericos
Classifique cada numero indicando a quais conjuntos (N, Z, Q, R)
ele pertence: -7, 0, 3/4, √5, 2.5
"""

import math

print("=" * 60)
print("  Exercicio 1: Classificacao de Numeros")
print("=" * 60)
print()

numeros = {
    "-7":  -7,
    "0":   0,
    "3/4": 3/4,
    "√5":  math.sqrt(5),
    "2.5": 2.5,
}

classificacao = {
    "-7":  {"N": False, "Z": True,  "Q": True,  "R": True,  "just": "Inteiro negativo, nao natural"},
    "0":   {"N": True,  "Z": True,  "Q": True,  "R": True,  "just": "Natural (0 >= 0), logo Z, Q, R"},
    "3/4": {"N": False, "Z": False, "Q": True,  "R": True,  "just": "Fracao p/q (3/4), racional mas nao inteiro"},
    "√5":  {"N": False, "Z": False, "Q": False, "R": True,  "just": "Irracional (nao pode ser expresso como p/q)"},
    "2.5": {"N": False, "Z": False, "Q": True,  "R": True,  "just": "Decimal exato = 5/2, racional"},
}

# Tabela
sim, nao = "V", "-"
print(f"  {'Numero':<8} {'N':>3} {'Z':>3} {'Q':>3} {'R':>3}   Justificativa")
print(f"  {'─'*8} {'─'*3} {'─'*3} {'─'*3} {'─'*3}   {'─'*40}")

for nome in numeros:
    c = classificacao[nome]
    print(f"  {nome:<8} "
          f"{sim if c['N'] else nao:>3} "
          f"{sim if c['Z'] else nao:>3} "
          f"{sim if c['Q'] else nao:>3} "
          f"{sim if c['R'] else nao:>3}   "
          f"{c['just']}")

# Verificacao computacional
print("\n  Verificacao com Python:")
for nome, valor in numeros.items():
    print(f"    {nome:>4} = {valor}  (tipo: {type(valor).__name__})")
