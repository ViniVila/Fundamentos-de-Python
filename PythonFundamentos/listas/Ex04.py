#4. Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if).

numeros = [3, 8, 1, 9, 4, 7]
numeros_maiores_que_cinco = []

for num in numeros:
    if num > 5:
        #num = 3 por que é o primero da lista
        numeros_maiores_que_cinco.append(num)