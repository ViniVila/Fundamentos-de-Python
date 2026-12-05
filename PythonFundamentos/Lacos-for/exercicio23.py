#23) Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário.

#entrada
numero = float(input("Digite um numero: "))
    
#processamento / saída

print("tabuada do {numero}")

print()

for x in range(1,11) :
    print(f"{numero} x {x} = {numero * x}")

