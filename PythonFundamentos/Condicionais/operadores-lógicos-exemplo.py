#operadores lógicos
#and - ambas as expressôes devem retornar verdadeira
#or -basta apenas uma das expressões retornar verdadeira
#not - inverte o resultado das expressões lógica

idade = int(input("qual é sua idade"))
ingresso = input("voce tem ingresso s/n?")

#conjugar com operador and
if idade >= 18 and ingresso == True :
    print("Seja bem vinda a festa")
else:
    print("vc nao pode entrar na festa")