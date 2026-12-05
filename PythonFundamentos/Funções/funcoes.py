#definições da funções
def saudacao() :
    print("Olá")

    #crie uma função com o nome que você quiser e que print qualquer coisa
    #você deverá chamar essa função.abobora
def minhaFuncao() :
    print("Eu sou uma nova função!")

def imprimeNome(nome) :
    print(f"Nome informado: {nome}")

def nomeCompleto(nome, sobrenome) :
    print(f"Nome: {nome}")
    print(f"sobrenome: {sobrenome}")
    print(f"Nome completo: {nome} {sobrenome}")

def dobro(n):
    print(f"Dobro de {n} é {n * 2}")






#função retorno
def devolveLivro(livro):
    return f"Devolução: {livro}"




#codigo do programa
saudacao()
minhaFuncao()
imprimeNome("Vinicius")
imprimeNome("Vila")
print("")
nomeCompleto("Vinicius", "Vila Nova ")
dobro(50)
devolveLivro("Livro Ferrari")
Devolução = devolveLivro("Livro Ferrari")
print(Devolução)