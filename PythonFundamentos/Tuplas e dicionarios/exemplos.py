#----------------TUPLAS-------------------

lista = [645, 84.0, "Python"]

tuplas = ()
data_nascimento = (8 , 1 , 2009)

print(data_nascimento[2]) #imprime o ano de nascimento

dia , mes, ano = data_nascimento #desempacotamento da tupla
print(f"O Vinícius nasceu em no dia: {dia}, no  mês de: {mes},  No ano: {ano}")


#----------------DICIONÁRIOS-------------------
aluno = ["Vinícius", "Thiago", "Kelvyn"]

aluno = {"nome": "Vinícius", "idade": 17, "nota": 10.0} # chave: valor

#o get serve para consultar alguma informação dentro do dicionário.
print(aluno.get("idade"))
print(aluno.items())

for chave, valor in aluno.items():
    print(chave, "->", valor)

aluno = [
    {"nome": "Vinícius", "idade": 17, "nota": 10.0, "email": "vinicius@email.com"}, # chave: valor
    {"nome": "Rogerio", "idade": 15, "nota": 8.0}, # chave: valor
    {"nome": "Kelvyn", "idade": 16, "nota": 5.0}, # chave: valor
    {"nome": "Rogerio", "idade": 18, "nota": 6.0}, # chave: valor

] #lista de dicionários

for i in alunos:
    print(i["nome"], "tirou a nota: ", i["nota"])


