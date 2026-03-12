"""
Exercicio 4 — Python
Use math.sqrt() e expoentes fracionarios para calcular √50
e compare os resultados. Sao iguais?
"""

import math

print("=" * 60)
print("  Exercicio 4: Comparacao de metodos para √50")
print("=" * 60)
print()

metodo1 = math.sqrt(50)
metodo2 = 50 ** 0.5
metodo3 = 50 ** (1/2)

print(f"  math.sqrt(50) = {metodo1:.15f}")
print(f"  50 ** 0.5     = {metodo2:.15f}")
print(f"  50 ** (1/2)   = {metodo3:.15f}")
print()
print(f"  math.sqrt(50) == 50 ** 0.5  ?  {metodo1 == metodo2}")
print(f"  math.sqrt(50) == 50 ** (1/2)?  {metodo1 == metodo3}")
print()
print("  Conclusao: Ambos os metodos produzem o mesmo resultado.")
print("  Python usa aritmetica IEEE 754 para ambos.")
print()
print("  Valor simplificado: √50 = 5√2")
print(f"  5 x √2 = {5 * math.sqrt(2):.15f}")
print(f"  Igual?    {math.isclose(metodo1, 5 * math.sqrt(2))}")
