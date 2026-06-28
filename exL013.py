salário = float(input('Qual é o salário do funcionário? R$'))
novo = salário*1.15 #aumento de 15% é igual a 100% mais 15% que resulta em 115%=1,15 ou poderia ser posto como novo = salário + (n1 * 15/100)
print(f'Um funcionário que ganhava R${salário}, com 15% de aumento, passa a receber R${novo:.2f}')