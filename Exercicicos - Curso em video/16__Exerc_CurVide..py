import math
print('Neste projeto iremos mostra o número inteiro de um número com vírgula')
num = float(input('Digite um número?'))
print('O número {} tem a sua porção inteira é {}'.format(num, math.trunc(num)))
# Ou poderia apenas importa o trunc
# from match import trunc