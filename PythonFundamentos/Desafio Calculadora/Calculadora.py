print()
print()
print("|**************************************************|")
print("|                   Calculadora                    |")
print("|                     Versão 1                     |")
print("|**************************************************|")
print()
print()

#funções
def somar(n1,n2):
    return n1 + n2

def subtrair(n1,n2):
    return n1 - n2

def multiplicar(n1,n2):
    return n1 * n2

def dividir(n1,n2):
    if n2 == 0 :
        print("Indefinido - divisão por zero")
    else:
        return n1 / n2

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
opcao = -1.0

while opcao != 0.0 :
    print("Menu")
    print("\t1) Somar")
    print("\t2) Subtrair")
    print("\t3) Multiplicar")
    print("\t4) Dividir")
    print("\t0) Sair do Programa")
    opcao = float(input("Escolha a opção desejada: "))

    if opcao == 1.0 :
        soma = somar(num1,num2)
        print(f"O Resultado desta soma é {soma}")
    elif opcao == 2.0 :
        subtracao = subtrair(num1,num2)
        print(f"O Resultado desta subtração é {subtracao}")
    elif opcao == 3.0 :
        multiplicacao = multiplicar(num1,num2)
        print(f"O Resultado desta multiplicação é {multiplicacao}")
    elif opcao == 4.0 :
        print("Divisão")
        print("Subtração")
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        divisao = dividir(num1,num2)
        if num2 == 0 :
            print(f"Resultado da Subtração: {divisao:.2f}")
    elif opcao == 0.0 :
        print("Sair do Programa")
    else:
        print("Opção inválida")