#selection.sort.py
#Selection Sort simples para lista de números

valores = [22, 7, 31, 14, 3, 26, 18, 9, 42, 1, 29, 11, 5, 16, 8]
print('Valores antes:')
print(valores)

for i in range(len(valores)):
    menor = i
    for j in range(i + 1, len(valores)):
        if valores[menor] > valores[j]:
            menor = j
    valores[i], valores[menor] = valores[menor], valores[i]

print('\nValores depois do Selection Sort:')
print(valores)
