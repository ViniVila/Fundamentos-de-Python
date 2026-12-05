print("***************")
print("* MEU SISTEMA *")
print("***************")


# citar um menu e opções:
#  1) soma total
#  2) tabuada

#Desenha o menu
print("Escolha uma opção:")
print("\t 1) Soma total ") #\t faz com que gere um espaço da linha
print("\t 2) Tabuada ")
opcao = int(input("Opção: ")) #Capitura a opção que o usuário digitar

if opcao == 1 :
    print("Você escolheu a opção 1")
    total = 0
    
    for x in range(1, 3) :
        n = int(input("Digite um número: "))
        total = total + n
        print(f"soma total: {total}")

else :
    print("Você escolheu a opção 2")
    numero = int(input("Digite um numero: "))
    

    print(f"tabuada do {numero}")

    print()

    for x in range(1 , 11) :
        print(f"{numero} x {x} = {numero * x}")