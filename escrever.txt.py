#escrever.txt.py
#Escrever texto em um arquivo novo usando lista e append

texto = list()
texto.append('exemplo1')
texto.append('exemplo2')
texto.append('exemplo3')
texto.append('exemplo4')

with open('texto.txt', 'w', encoding='utf-8') as arquivo:
    for linha in texto:
        arquivo.write(linha + '\n')

print('Arquivo texto.txt criado com sucesso.')
