num = int(input('Digite um número de 0 a 999: '))

centena = num // 100
dezena = num // 10 % 10
unidade = num % 10

print('O número decomposto é: centena = {}, dezena = {}, unidade = {}'.format(centena, dezena, unidade))