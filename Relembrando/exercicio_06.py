#Desenvolva um programa que solicite a quantidade de atendimentos 
# realizados em cada serviço e apresente:
#1. Faturamento individual de cada serviço.
#2. Faturamento bruto total.
#3. Quantidade total de atendimentos.
#4. Ticket médio por atendimento.
#5. Comissão do barbeiro, considerando 50% do faturamento bruto.
#6. Valor restante para a barbearia.
#7. Percentual de participação de cada serviço no faturamento total.
#O ticket médio representa quanto, em média, foi recebido por atendimento.
print(" === Relatório da barbearia === ")

print("Faturamento por serviço")
corte = 40
barba = 35 
combo = 70 

corte_dia = int(input("Digite a quantidade de cortes realizados hoje: "))
barba_dia = int(input("Digite a quantidade de barbas realizadas hoje: "))
combo_dia = int(input("Digite a quantidade de combos realizados hoje: "))

faturamento_corte = corte *corte_dia
faturamento_barba = barba * barba_dia
faturamento_combo = combo * combo_dia
print(f"Faturamento do serviço de corte: R${faturamento_corte:.2f}")
print(f"Faturamento do serviço de barba: R${faturamento_barba:.2f}")
print(f"Faturamento do serviço de combo: R${faturamento_combo:.2f}")

print("Resumo financeiro")

faturamento_total = faturamento_corte + faturamento_barba +faturamento_combo
print(f"Faturamento bruto total: R${faturamento_total:.2f}")

quantidade_total_atendimentos = corte_dia + barba_dia + combo_dia
print(f"Quantidade total de atendimentos: {quantidade_total_atendimentos}")

ticket_medio = faturamento_total / quantidade_total_atendimentos
print(f"Ticket médio por atendimento: R${ticket_medio:.2f}")

comissao_barbeiro = faturamento_total * 0.5
print(f"Comissão do barbeiro: R${comissao_barbeiro:.2f}")

valor_restante_barbearia = faturamento_total - comissao_barbeiro
print(f"Valor restante para a barbearia: R${valor_restante_barbearia:.2f}")

print("Participação no faturamento")

percentual_corte = (faturamento_corte / faturamento_total) * 100
percentual_barba = (faturamento_barba / faturamento_total) * 100
percentual_combo = (faturamento_combo / faturamento_total) * 100
print(f"Corte: {percentual_corte:.2f}%")
print(f"Barba: {percentual_barba:.2f}%")
print(f"Combo: {percentual_combo:.2f}%")
