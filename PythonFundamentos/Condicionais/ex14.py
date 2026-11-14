#14) Faça um programa receba dois valores e imprima qual é o maior número digitado.

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Compara os dois valores e imprime o maior
if num1 > num2:
  print(f"O maior número é: {num1}")
elif num2 > num1:
  print(f"O maior número é: {num2}")
else:
  print("Os dois números são iguais.")



