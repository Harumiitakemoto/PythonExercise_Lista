"""
Preencha uma lista com 20 números inteiros aleatórios sorteados entre 1 e 50 e exiba:
a. a lista com todos os itens armazenaods;
b. o somatório de todos os números conidos na lista;
c. o maior número da lista;
d. o menor número da lista.
"""
import random
numlist = []
for _ in range(20):
    num = random.randint(1,50)
    numlist.append(num)

print(numlist)
print(f'Somatório:{sum(numlist)}')
print(f'O maior número é: {max(numlist)}')
print(f'O menor número é: {min(numlist)}')
