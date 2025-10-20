"""Solicite uma quantidade indeterminada de notas de alunos (até que seja informada uma nota menor que zero). Após a entrada de dados, exiba:
a. A quantidade de notas que foram informadas;
b. Todas as notas na ordem que foram informadas;
c. A média aritimética de todas as notas;
d. A quantidade de notas acima da média."""

alunos = []
notas = []

while notas >= 0:
    alunos = input("Digite o nome do aluno: ")
    notas = float(input("Digite a nota: "))
