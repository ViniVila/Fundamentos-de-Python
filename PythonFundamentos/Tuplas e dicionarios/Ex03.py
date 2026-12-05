#Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone;
# se não existir, mostre "Contato não encontrado" (dica: use .get()).

agenda = {
    "Lucky": "123456789",
    "Bob Cruz": "987654321",
    "Max": "555555555"
}

nome = input("Digite o nome do contato: ")
telefone = agenda.get(nome)

if telefone:
    print(f"Telefone de {nome}: {telefone}")
else:
    print("Contato não encontrado.")