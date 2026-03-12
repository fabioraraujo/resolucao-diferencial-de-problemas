"""
Exercicio 3 — Potenciacao
Verdadeiro ou Falso: "(-3)^2 = -9". Justifique.
"""

print("=" * 60)
print("  Exercicio 3: Verdadeiro ou Falso")
print("=" * 60)
print()
print('  Afirmacao: "(-3)^2 = -9"')
print()
print(f"  Resposta: FALSO")
print()
print("  Justificativa:")
print("  (-3)^2 = (-3) x (-3) = +9")
print("  Negativo x Negativo = Positivo")
print()
print("  Cuidado com a notacao:")
print(f"    (-3)^2 = (-3) x (-3) = {(-3)**2}   <- base negativa elevada ao quadrado")
print(f"    -3^2   = -(3 x 3)   = {-(3**2)}   <- so o 3 e elevado, depois aplica o negativo")
print()
print("  Os parenteses fazem toda a diferenca!")
print()
print("  Em Python:")
print(f"    (-3) ** 2 = {(-3)**2}")
print(f"    -(3 ** 2) = {-(3**2)}")
