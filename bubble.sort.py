#bubble.sort.py
#Bubble Sort para lista de números

def bubbleSort(array):
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp
    return array

valores = [33, 5, 18, 1, 26, 49, 2, 15, 40, 21, 8, 30, 19, 12, 4]
print('Valores antes:')
print(valores)

bubbleSort(valores)
print('\nValores depois do Bubble Sort:')
print(valores)
