"""
Solicite nomes e idades de 10 pessoas. Armazene os nomes em uma lista e as idades em outra lista.
Na sequencia, exiba os nomes de todas as pessoas que possuem idade maior ou igual a 18 anos"""

nomelista = []
idadelista = []

for i in range(10):
    nome = input("Informe o nome: ")
    nomelista.append(nome)
    idade = int(input("Informe a idade:"))
    idadelista.append(idadelista)

for indice in range(len(idadelista)):
    if idadelista[indice] >=18:
        print(f'{nomelista} - {idadelista}')