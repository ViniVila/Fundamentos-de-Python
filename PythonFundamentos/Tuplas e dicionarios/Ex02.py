#Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria".

produto = {
    "nome": "Notebook",
    "preco": 2500.00,
    "estoque": 10
}

produto["preco"] *= 1.1
produto["categoria"] = "Eletrônicos"
print(produto)