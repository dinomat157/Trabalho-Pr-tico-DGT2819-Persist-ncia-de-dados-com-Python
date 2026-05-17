#kdd.py
#Ler palavras de um arquivo e comparar ordenações

import time


def bubble_sort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    return array


def selection_sort(array):
    n = len(array)
    for i in range(n):
        menor = i
        for j in range(i + 1, n):
            if array[j] < array[menor]:
                menor = j
        array[i], array[menor] = array[menor], array[i]
    return array


# Ler palavras do arquivo
palavras = []
with open('loremipsum.txt', 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        itens = linha.split()
        for palavra in itens:
            palavras.append(palavra)

print('Total de palavras lidas:', len(palavras))

# Copias para cada metodo
palavras_para_sort = palavras.copy()
palavras_para_bubble = palavras.copy()
palavras_para_selection = palavras.copy()

# Ordenacao nativa
inicio = time.time()
palavras_para_sort.sort()
fim = time.time()
print('\nTempo sort nativo:', fim - inicio)

# Bubble Sort
inicio = time.time()
bubble_sort(palavras_para_bubble)
fim = time.time()
print('Tempo Bubble Sort:', fim - inicio)

# Selection Sort
inicio = time.time()
selection_sort(palavras_para_selection)
fim = time.time()
print('Tempo Selection Sort:', fim - inicio)

# Gravar resultado final em arquivo
with open('palavras_ordenadas.txt', 'w', encoding='utf-8') as saida:
    for palavra in palavras_para_sort:
        saida.write(palavra + '\n')

print('\nArquivo palavras_ordenadas.txt criado com as palavras ordenadas.')
