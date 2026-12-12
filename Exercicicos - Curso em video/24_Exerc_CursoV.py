print('Vamos indentificar neste programa se a cidade que vocÊ nasceu tem santo no nome')
CN = str( input('Em que cidade que você nasceu?'))
print(CN[0:5] == 'Santo' or 'santo' in CN)