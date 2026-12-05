import random

n1 = str(input("Digite o nome do primeiro aluno: "))
n2 = str(input("Digite o nome do segundo aluno: "))
n3 = str(input("Digite o nome do terceiro aluno: "))
n4 = str(input("Digite o nome do quarto aluno: "))
n5 = str(input("Digite o nome do quino aluno: "))
n6 = str(input("Digite o nome do sexto aluno: "))

lista = [n1, n2, n3, n4, n5, n6]

random.shuffle(lista)
print('A ordem escolhida para a apresentação foi {}'.format(lista))
