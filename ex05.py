"""Preencha a lista com 10 números aleatórios. Na sequência, solicite um número ao usuário e informe quantas vezes esse número aparece na lista"""
import random

list = []

for _ in range (10):
    num = random.randint(1,10)
    list.append(num)
print(list)
new = int(input("Digite o número que deseja contar: "))

print(f'O número escolhido aparece {list.count(new)} vezes')