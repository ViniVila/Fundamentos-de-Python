#Definimos uma informação recebendo seu valor usamos o:
#nome = Vinícius

#Para listas usamos o:
#nomes = ["Vila", "Kelvyn", "Samantha"]

#Podemos usar string, float e int
#Usamos o numero zero contando como 1.
#Nicolas 0
#Kelvyn 1
#Samantha 2

#aleatorios =  [1.67 , 22 , "texto"]


#--------------------- MANIPULAÇÃO DE LISTAS ---------------------

#Criar listas
frutas = ["maça" , "banana" , "limão" , "abóbora" , "tomate"]


#A lista toda usamos o print(frutas)
print(*frutas)
#Para pegar uma em especifico colocamo o indice de fruta que queremos
print(frutas[2])
#Para concatenar
print(f"A fruta do indice 2 é: {frutas[2]}")
#Para não aparecer com colchetes colocamos o "*"

#define qual caractere ou texto aparece entre vários valores exibidos na saída ex:
print(*frutas, sep = ", ❤️")

#adicionar um item no fim da lista
frutas.append("pera")

#aparecer lista
print(frutas)

#Para incluirmos em qualquer lugar da lista, o zero representa o indice
frutas.insert(0, "carambola ")

#para remover um item 
frutas.remove("banana")
print(frutas)
frutas.pop(0)

#sort prioriza a ordem alfabética, mas se tiver letras maiúsculas e minúsculas, ele vai colocar as maiúsculas primeiro
frutas.sort(key=str.lower)
print(frutas)

#quero imprimir a qtd de itens da lista
print(len(frutas))

#trabalhando com lista e laços de repetição
 
itens_compra = ["arvore de natal" , "bola" , "presente" , "luzes"]

#a palavra item, ela serve como uma variavel temporária, que vai receber cada item da lista, e vai rodar até o final da lista
for item in itens_compra:
    print(item)

