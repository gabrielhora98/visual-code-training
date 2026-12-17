#Objetivo
# Uma empresa deseja analisar seu faturamento durante três meses.
# Desenvolva um programa que solicite o faturamento de janeiro, fevereiro e março e calcule:
# - Faturamento total do trimestre.
# - Média mensal de faturamento.
# - Maior faturamento.
# - Menor faturamento.
# - Diferença entre o maior e o menor faturamento.

print("=== Análise de vendas ===")
janeiro = float(input("Digite o faturamento de Janeiro: "))
fevereiro = float(input("Digite o faturamento de Fevereiro: "))
marco = float(input("Digite o faturamento de Março: "))

print("=== Relatório trimestral ===")

faturamento_total = janeiro + fevereiro + marco
media_mensal = faturamento_total / 3
maior_faturamento = max(janeiro, fevereiro, marco)
menor_faturamento = min(janeiro, fevereiro, marco)
diferenca_faturamento = maior_faturamento - menor_faturamento

print(f"Faturamento total: {faturamento_total:.2f}")
print(f"Média mensal: {media_mensal:.2f}")
print(f"Maior faturamento: {maior_faturamento:.2f}")
print(f"Menor faturamento: {menor_faturamento:.2f}")
print(f"Diferença: {diferenca_faturamento:.2f}")
