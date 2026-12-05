#22) Faça um programa que imprima os números ímpares de 0 a 50;

for x in range(1 ,51 ,2) :
    # imprimi os números de 2 em 2 começando pelo numero 1
    print(f"Número atual {x}")

print("")
print("fim de programa")


print("OUTRA SOLUÇÃO")

 #variação da mesma solução com numeros pares e impares

for x in range(0, 51) :
    #se o número atual for ímpar imprime senão vai pro proximo
    if x % 2 == 1 : 
        print(f"numero ímpar: {x}")

#todo número módulo de 2 ou é 0 (par) ou é ímpar 
        print()
        print("fim de programa")



print("OUTRA SOLUÇÃO")


for x in range(0, 51) :
    #se o resto da divisão for zero o numero é par
    if x % 2 == 0: 
        print(f"numero {x} é par")
    else:
        print(f"numero {x} é impar")


    print()
    print("fim de programa")