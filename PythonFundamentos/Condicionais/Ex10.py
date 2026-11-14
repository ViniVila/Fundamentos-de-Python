#Elabore um programa para cálculo de preços de produtos que solicite o preço de
#compra do produto e o percentual a ser aplicado em cima desse valor para a venda.
#Calcule e exiba o preço de venda do produto. Se o percentual a ser aplicado for
#inferior a 50%, exiba uma mensagem informando ao usuário que o produto será
#vendido com uma margem muito pequena de lucro.

preco = float(input ("Digite o valor do produto: "))
Percentual = float(input ("Digite o porcentual: "))

Resultado = preco * Percentual / 100 + preco
print(Resultado)
if Resultado < 50: 
    print(f"O percentual será: {Resultado} a margem está muito abaixa para ganhar o lucro")
else:
        print("A margem está certa")

        # linha 7 e linha 8 define variáveis.
        # em quanto, a linha 10,  calcula a venda e o exibe / calcula percentual
        # o resto são linha para tomada de desições 



