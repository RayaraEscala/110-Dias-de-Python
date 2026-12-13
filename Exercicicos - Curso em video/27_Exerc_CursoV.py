nomeCompleto = input('Digite seu nome completo: ')
primeiro = nomeCompleto.split()[0]
ultimo = nomeCompleto.split()[-1]
print('O seu primeiro nome é {}'.format(primeiro))
print('O seu ultimo nome é {}'.format(ultimo))
print('É um prazer te conhecer {} {}'.format(primeiro, ultimo))