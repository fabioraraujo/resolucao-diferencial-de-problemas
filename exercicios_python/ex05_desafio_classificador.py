"""
Exercicio 5 (Desafio) — Python
Escreva um programa que receba um numero do usuario com input()
e determine se ele e inteiro, racional ou irracional.
(Dica: use isinstance() e math.isfinite())
"""

import math
from fractions import Fraction

print("=" * 60)
print("  Exercicio 5 (Desafio): Classificador interativo")
print("=" * 60)
print()


def analisa_entrada(texto):
    """Analisa uma string e determina se o numero e inteiro, racional ou irracional."""
    texto = texto.strip()

    # Tenta como inteiro
    try:
        valor = int(texto)
        print(f"  '{texto}' => {valor} e INTEIRO")
        return
    except ValueError:
        pass

    # Tenta como float
    try:
        valor = float(texto)
    except ValueError:
        # Tenta como fracao (ex: "3/4")
        try:
            partes = texto.split("/")
            if len(partes) == 2:
                num, den = int(partes[0]), int(partes[1])
                if den == 0:
                    print(f"  '{texto}' => Divisao por zero! Indefinido.")
                    return
                print(f"  '{texto}' => {num/den} e RACIONAL (fracao {num}/{den})")
                return
        except ValueError:
            pass
        print(f"  '{texto}' => Entrada invalida!")
        return

    if not math.isfinite(valor):
        print(f"  '{texto}' => Nao e um numero real finito.")
        return

    # Float que e inteiro disfarçado
    if valor == int(valor):
        print(f"  '{texto}' => {valor} e equivalente ao INTEIRO {int(valor)}")
        return

    # Verifica racionalidade
    frac = Fraction(valor).limit_denominator(10**6)
    if abs(float(frac) - valor) < 1e-10:
        print(f"  '{texto}' => {valor} e RACIONAL (aprox. {frac})")
    else:
        print(f"  '{texto}' => {valor} e provavelmente IRRACIONAL")


# Demonstracao com entradas simuladas
print("  Demonstracao com entradas simuladas:\n")

entradas = ["42", "-7", "3.0", "0.75", "3/4", "1/3",
            "3.14159265358979", "1.41421356237"]

for entrada in entradas:
    analisa_entrada(entrada)

# Versao interativa
print()
print("  Para usar interativamente, descomente o bloco abaixo:")
print()
print("  # while True:")
print('  #     entrada = input("Digite um numero (ou sair): ")')
print('  #     if entrada.strip().lower() == "sair":')
print("  #         break")
print("  #     analisa_entrada(entrada)")
