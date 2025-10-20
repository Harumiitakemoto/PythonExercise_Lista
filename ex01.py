"""
Solicite 10 números inteiros ao usuário e armazene os números pares em uma lista,
e os números ímpares em outra lista. Exiba as duas listas ao usuário.
"""

lista_pares = []
lista_impares = []

for i in range(10):
    numero = int(input('Informe o numero: '))
    if numero % 2 == 0:
        lista_pares.append(numero)
    else:
        lista_impares.append(numero)

print(f'Pares: {lista_pares}')
print(f'Ímpares: {lista_impares}')