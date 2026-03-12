"""
Exercicio 2 — Conjuntos Numericos
Verdadeiro ou Falso:
"Todo numero natural e tambem um numero inteiro." Justifique.
"""

print("=" * 60)
print("  Exercicio 2: Verdadeiro ou Falso")
print("=" * 60)
print()
print('  Afirmacao: "Todo numero natural e tambem um numero inteiro."')
print()
print("  Resposta: VERDADEIRO")
print()
print("  Justificativa:")
print("  N = {0, 1, 2, 3, ...}")
print("  Z = {..., -2, -1, 0, 1, 2, ...}")
print()
print("  Todo elemento de N tambem aparece em Z, portanto N e")
print("  subconjunto de Z (N c Z).")
print()
print("  Isso significa que todo natural e, por definicao,")
print("  tambem um inteiro.")

# Verificacao computacional
print()
print("  Verificacao computacional:")
naturais_teste = [0, 1, 2, 5, 10, 100]
for n in naturais_teste:
    eh_inteiro = isinstance(n, int)
    print(f"    {n} e natural e inteiro? {eh_inteiro}")
