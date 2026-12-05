opcao = "-1"

while opcao != "0": #false

    print("Escolha uma opção:")
    print("\t 1) Opção 1")
    print("\t 2) Opção 2")
    print("\t 3) Opção 3")
    print("\t 4) Opção 4")
    print("\t 0) Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("Você escolheu a Opção 1")

    elif opcao == "2":
        print("Você escolheu a Opção 2")

    elif opcao == "3":
        print("Você escolheu a Opção 3")

    elif opcao == "4":
        print("Você escolheu a Opção 4")
    
    elif opcao == "0" :
        print("Sair do programa")

    else:
        print("Opção inválida!")