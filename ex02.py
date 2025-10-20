"""
Preencha uma lista com 10 números inteiros digitados pelo usuário e exiba:
A média aritmética dos números armazenados na lista.
O somatório dos números pares armazenados na lista.
"""

# Preenche a lista com 10 números
lista = []
for i in range(10):
    numero = int(input('Numero: '))
    lista.append(numero)
print(lista)

soma_pares = 0
for numero in lista:
    if numero % 2 == 0:
        soma_pares += numero

media = sum(lista) / len(lista)

print(f'Média dos número: {media:.2f}')
print(f'Somatório dos números pares {soma_pares:.2f}')