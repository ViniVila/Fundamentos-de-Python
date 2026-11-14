#8) Faça um programa que receba o nome, cargo e salário de um funcionário. Se o
#funcionário ganhar abaixo de 1000 reais, calcule o salário acrescido de 10%. Ao final
#exiba o nome, o cargo e o salário desse funcionário.

Nome = str(input("Digite seu nome:"))
print()
Cargo = str(input("Digite seu Cargo:"))
print()
Salario = float(input("Digite seu Salario:"))
#Esses de cima são definições de variáveis , para assim , fazer a multiplicação

if Salario <= 1000:
    Salario =  1000 * 1.10
    

print(f"Seu salário é {Salario} ") 
print()
print (f"Seu nome é {Nome}")
print() 
print(f"Seu cargo é {Cargo}")
print()