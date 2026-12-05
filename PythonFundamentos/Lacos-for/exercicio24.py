#24 Faça um programa que imprima na tela a tabuada de 1 a 10

#imprimir todas as tabuadas de 1 ao 10
for tabuada in range(1, 11) :
    print(f"Tabuada do {tabuada}")
    print("{Numero} x {x} = {numero * x}")


    #OUTRA SOLUÇÃO
for tabuada in range(1, 11) :
    print(f"Tabuada do {tabuada}")

    print(f"{tabuada} x 1 = {tabuada * 1}")
    print(f"{tabuada} x 2 = {tabuada * 2}")
    print(f"{tabuada} x 3 = {tabuada * 3}")
    print(f"{tabuada} x 4 = {tabuada * 4}")
    print(f"{tabuada} x 5 = {tabuada * 5}")
    print(f"{tabuada} x 6 = {tabuada * 6}")
    print(f"{tabuada} x 7 = {tabuada * 7}")
    print(f"{tabuada} x 8 = {tabuada * 8}")
    print(f"{tabuada} x 9 = {tabuada * 9}")
    print(f"{tabuada} x 10 = {tabuada * 10}")
    print()

    #OUTRA SOLUÇÃO
for tabuada in range(1, 11) :
    print(f"Tabuada do {tabuada}")

for i in range(1, 11) :
    print(f"{tabuada} x {i} = {tabuada * i}")

    print()