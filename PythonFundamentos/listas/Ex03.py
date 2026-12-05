#3. Peça ao usuário 4 números, guarde numa lista e mostre a soma

# jeito Eduardo

total = 0

numeros = []
for Numbers in range(4):
    num = float(input("Digite um número: "))
    numeros.append(num)

    print(numeros)

    for x in range(4):
        total += numeros[x]

print(f"A soma dos números é: {total}")

# jeito Samantha

total = 0

numeros = []
for Numbers in range(4):
    num = float(input("Digite um número: "))
    numeros.append(num)

    print("A lista:", numeros)
    #sum -> somar todos os itens da lista
    print("A soma dos números é:", sum(numeros))