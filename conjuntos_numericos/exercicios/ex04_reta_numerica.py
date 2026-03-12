"""
Exercicio 4 — Conjuntos Numericos
Represente na reta numerica os numeros: -2, 0, 1/2, √2 e 3.
"""

import math

print("=" * 60)
print("  Exercicio 4: Representacao na Reta Numerica")
print("=" * 60)
print()

pontos = {
    "-2":  -2.0,
    "0":    0.0,
    "1/2":  0.5,
    "√2":   math.sqrt(2),
    "3":    3.0,
}

# Valores ordenados
ordenados = sorted(pontos.items(), key=lambda x: x[1])

print("  Valores decimais (ordenados):")
for nome, valor in ordenados:
    print(f"    {nome:<5} = {valor:.4f}")

# Reta numerica visual
print()
print("  Reta numerica:")
print()

# Escala: de -3 a 4, cada unidade = 10 caracteres
escala = 10
inicio, fim = -3, 4
largura = (fim - inicio) * escala

# Linha da reta
reta = list("─" * (largura + 1))

# Marca posicoes
for nome, valor in pontos.items():
    pos = int((valor - inicio) * escala)
    if 0 <= pos <= largura:
        reta[pos] = "●"

print("  " + "".join(reta))

# Escala numerica
print("  ", end="")
for i in range(inicio, fim + 1):
    print(f"{i:<{escala}}", end="")
print()

# Legenda
print()
print("  Legenda:")
for nome, valor in ordenados:
    pos_relativa = valor - inicio
    print(f"    ● {nome:<5} = {valor:.4f}")
