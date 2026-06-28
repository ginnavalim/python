'''
valor_casa = float(input('Qual o valor da casa: R$'))
salario_comprador = float(input('Salário do comprador: R$'))
anos_financiamento = int(input('Quantos anos de financiamento? '))
valor_prestacao = (valor_casa / anos_financiamento) / 12
print(f'Para pagar uma casa de R${valor_casa:.2f} em {anos_financiamento} anos a prestação será de R${valor_prestacao:.2f}.')
limite = 0.3 * salario_comprador
if valor_prestacao>limite:
    print('Empréstimo NEGADO!')
else:
    print('Empréstimo CONCEDIDO!')
'''

valor_casa = float(input('Qual o valor da casa: R$'))
salario_comprador = float(input('Salário do comprador: R$'))
anos_financiamento = int(input('Quantos anos de financiamento: '))

valor_prestacao = (valor_casa / anos_financiamento) / 12

print(f'Para pagar uma casa de R${valor_casa} em {anos_financiamento} anos a prestação será de R${valor_prestacao:.2f}.')

sla = 0.3 * salario_comprador

# -------------------------------
# MINHA LÓGICA (comentada)
# Aqui eu pensei no ERRO (quando deve negar)
# Se a prestação for maior que 30% do salário → NEGADO
"""
if valor_prestacao > sla:
    print('Empréstimo NEGADO!')
else:
    print('Empréstimo CONCEDIDO!')
"""
# -------------------------------


# -------------------------------
# LÓGICA DO PROFESSOR (ATIVA)
# Aqui a lógica pensa no ACERTO (quando pode aprovar)
# Se a prestação for menor ou igual a 30% do salário → CONCEDIDO
if valor_prestacao <= sla:
    print('Empréstimo CONCEDIDO!')
else:
    print('Empréstimo NEGADO!')
# -------------------------------


# -------------------------------
# RESUMO DA DIFERENÇA:
# As duas formas estão corretas e fazem a mesma coisa.
#
# Minha versão:
# → foca no erro (quando negar)
#
# Versão do professor:
# → foca no acerto (quando aprovar)
#
# DICA IMPORTANTE:
# Em programação, geralmente é melhor pensar:
# "Qual é a condição para dar CERTO?"
#
# Isso deixa o código mais claro e fácil de entender.
# -------------------------------