
nome = input('Digite o seu nome completo:')
print('Seu nome com letra maiuscula é igual {}'.format(nome.upper()))
print('Seu nome em minuscula é igual {}'.format(nome.lower()))
print('Seu nome tem ao todo {} letras'.format(len(nome) - nome.count(' ')))