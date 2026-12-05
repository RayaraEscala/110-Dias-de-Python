import math

print('Neste projeto vamos calcular o cateto oposto')

cateto_adjacente = float(input('Insira o cateto adjacente: '))
hipotenusa = float(input('Insira o valor da hipotenusa: '))

if hipotenusa <= cateto_adjacente:
    print('Erro: a hipotenusa deve ser maior que o cateto adjacente.')
else:
    cateto_oposto = math.sqrt((hipotenusa ** 2) - (cateto_adjacente ** 2))
    print(f'O valor do cateto oposto é {cateto_oposto}')