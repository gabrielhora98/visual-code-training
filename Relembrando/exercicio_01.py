# Objetivo
#Desenvolva um programa que solicite ao usuário:
#- Nome;
#- Idade;
#- Cidade onde mora.
#O programa deverá apresentar essas informações e 
#calcular quantos anos o usuário terá daqui a cinco anos.

print("vamos começar!")
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
cidade = input("Digite sua cidade: ")

print(f"Voce se chama {nome}, tem {idade} anos e mora na cidade de {cidade}")

idade_futura = idade + 5
print(f"Daqui a 5 anos voce tera {idade_futura} anos")