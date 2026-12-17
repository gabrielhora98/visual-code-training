#Objetivo
#Desenvolva um programa que solicite ao usuário:
#- Salário mensal;
#- Gastos com alimentação;
#- Gastos com transporte;
#- Gastos com moradia;
#- Gastos com lazer.
#O programa deverá calcular o total de despesas, o saldo restante e a 
# porcentagem do salário comprometida com as despesas.

print("=== Controle Financeiro ===")

salario_mensal = float(input("Digite seu salário mensal: "))
gastos_alimentacao = float(input("Digite seus gastos com alimentação: "))
gastos_transporte = float(input("Digite seus gastos com transporte: "))
gastos_moradia = float(input("Digite seus gastos com moradia: "))
gastos_lazer = float(input("Digite seus gastos com lazer: "))

total_despesas = gastos_alimentacao + gastos_transporte + gastos_moradia + gastos_lazer
saldo_restante = salario_mensal - total_despesas
salario_comprometido = (total_despesas / salario_mensal) * 100

print("=== Relatorio financeiro === ")
print(f"Salário mensal: {salario_mensal:.2f}")
print(f"Total de despesas: {total_despesas:.2f}")
print(f"Saldo restante: {saldo_restante:.2f}")
print(f"Salário comprometido: {salario_comprometido:.2f}%")
