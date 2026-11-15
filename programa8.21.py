# Programa 8.21: Módulo soma que importa função

from programa8_19 import valida_inteiro

L = []

for x in range(10):
    L.append(valida_inteiro("Digite um número: ", 0, 20))
print(f"Soma: {sum(L)}")
