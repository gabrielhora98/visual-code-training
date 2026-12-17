#Objetivo
#Desenvolva um programa que solicite a idade de uma pessoa e 
#pergunte se ela possui cadastro ativo, permitindo que responda sim ou não.
#Para acessar o sistema, a pessoa deverá atender simultaneamente a duas condições:
#- Ter 18 anos ou mais.
#- Possuir cadastro ativo.
#O programa deverá retornar True quando o acesso for permitido e False quando não for permitido.

print("=== Validação de acesso! ===")

idade = int(input("Digite sua idade: "))
cadastro_ativo = input("Possui cadastro ativo? (sim/nao): ")



acesso_permitido = idade >= 18 and cadastro_ativo == "sim"
print(f"acesso permitido: {acesso_permitido}")