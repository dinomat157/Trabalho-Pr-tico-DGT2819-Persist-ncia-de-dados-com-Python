#array.sort.py
#ordenação de listas com o método sort do Python

numeros = [12, 5, 34, 1, 23, 9, 18, 7, 45, 3, 16, 29, 11, 2, 27]
print('Numeros originais:')
print(numeros)

# Ordena de forma crescente
numeros.sort()
print('\nOrdenado crescente:')
print(numeros)

# Ordena de forma decrescente
numeros.sort(key=None, reverse=True)
print('\nOrdenado decrescente:')
print(numeros)

# Lista de strings
campos = ['nome', 'dataNascimento', 'cpf', 'rg', 'endereco', 'telefone', 'email']
print('\nStrings originais:')
print(campos)

# Ordena strings crescentes
campos.sort()
print('\nStrings ordenadas crescente:')
print(campos)

# Ordena strings decrescentes
campos.sort(key=None, reverse=True)
print('\nStrings ordenadas decrescente:')
print(campos)
