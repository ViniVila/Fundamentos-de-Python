# Importações:
import random

# Criação do dicionário;
receitas = {
    "Macarronada": ["macarrão", "molho de tomate", "queijo"],
    "Arroz de forno": ["arroz", "bacon", "queijo"],
    "Sopa de legumes": ["cenora", "couve", "macarrão", "bacon"],
    "Tapioca": ["Leite condensado", "coco ralado"],
    "Omelete": ["ovo", "lemon peper"]
}

# Função 01: sortear os pratos conforme o numero de dias;
def sortear_cardapio(dias):
    return random.sample(list(receitas), dias) #list receitas: pega apenas as chaves;

# Função 02: pegar o cardapio gerado e salvar em um txt
def salvar(cardapio):
    with open("semana.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("CARDAPIO DA SEMANA\n")

        for prato in cardapio:
            arquivo.write(f"Prato: {prato} \n")

try:
    dias_inseridos_pelo_usuario = int(input("Quantos dias vamos planejar?"))
    # usando minha função sortear_cardapio:

    cardapio = sortear_cardapio(dias_inseridos_pelo_usuario)
    salvar(cardapio)

except ValueError:
    print("xiiii deu errado ein ")