"""
Exercicio 5 (Desafio) — Potenciacao
Simplifique a expressao: (a^3 · b^2)^2 / (a^2 · b)^3,
com a != 0 e b != 0.
"""

print("=" * 60)
print("  Exercicio 5 (Desafio): Simplifique")
print("=" * 60)
print()
print("  Expressao: (a^3 · b^2)^2 / (a^2 · b)^3")
print()
print("  Passo 1: Aplicar potencia de produto em cada parte")
print("    Numerador:   (a^3 · b^2)^2 = a^(3x2) · b^(2x2) = a^6 · b^4")
print("    Denominador: (a^2 · b)^3   = a^(2x3) · b^(1x3) = a^6 · b^3")
print()
print("  Passo 2: Dividir (quociente de mesma base)")
print("    a^6 · b^4")
print("    ─────────")
print("    a^6 · b^3")
print()
print("    = a^(6-6) · b^(4-3)")
print("    = a^0 · b^1")
print("    = 1 · b")
print("    = b")
print()
print("  Resultado: b")

# Verificacao numerica
print()
print("  Verificacao numerica:")
testes = [(2, 3), (3, 5), (4, 7), (10, 2)]
for a, b in testes:
    numerador = (a**3 * b**2) ** 2
    denominador = (a**2 * b) ** 3
    resultado = numerador / denominador
    print(f"    a={a}, b={b}: "
          f"{numerador} / {denominador} = {resultado:.0f}  (= b = {b})")
