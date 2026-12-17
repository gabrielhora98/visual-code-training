#Objetivo
# Desenvolva um programa que solicite dois números inteiros ao 
# usuário e apresente o resultado das sete operações aritméticas:
# - Adição;
# - Subtração;
# - Multiplicação;
# - Divisão;
# - Divisão inteira;
# - Resto da divisão;
# - Potenciação.

print("Bem vindo!")
primeiro_numero = int(input("Digite o primeiro numero: "))
segundo_numero = int(input("Digite o segundo numero: "))

print("=== Calculadora ===")

adicao = primeiro_numero + segundo_numero
print(f"soma: {adicao}")

subtracao = primeiro_numero - segundo_numero
print(f"subtração: {subtracao}")

multiplicacao = primeiro_numero * segundo_numero
print(f"multiplicação: {multiplicacao}")

divisao = primeiro_numero / segundo_numero
print(f"divisão: {divisao:.2f}")

divisao_inteira = primeiro_numero // segundo_numero
print(f"divisão inteira: {divisao_inteira}")

resto_divisao = primeiro_numero % segundo_numero
print(f"resto da divisão: {resto_divisao}")

potencia = primeiro_numero ** segundo_numero
print(f"potenciação: {potencia}")