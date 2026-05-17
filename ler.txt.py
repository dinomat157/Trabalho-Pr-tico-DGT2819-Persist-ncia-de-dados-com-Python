#ler.txt.py
#Ler um arquivo .txt e mostrar partes do seu conteúdo

with open('loremipsum.txt', 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()

print('Conteudo completo:')
print(conteudo)

with open('loremipsum.txt', 'r', encoding='utf-8') as arquivo:
    primeira_linha = arquivo.readline()

print('\nPrimeira linha:')
print(primeira_linha)

print('\nOs 3 primeiros caracteres:')
print(conteudo[:3])

with open('loremipsum.txt', 'r', encoding='utf-8') as arquivo:
    conteudo2 = arquivo.read()

print('\nConteudo lido com with novamente:')
print(conteudo2)
