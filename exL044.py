'''valor_produto = float(input('Preço das compras: '))
print('FORMAS DE PAGAMENTO')
print('[ 1 ] à vista dinheiro/cheque')
print('[ 2 ] à vista cartão')
print('[ 3 ] em até 2x no cartão')
print('[ 4 ] 3x ou mais no cartão')
metodo_pagamento = input('Qual é a opção? ')

#calculos:
a = valor_produto - (10/100 * valor_produto)
b = valor_produto - (5/100 * valor_produto)

if metodo_pagamento == '1':
    print(f'O valor a ser pago terá um desconto de 10%, ficando por R${a}.')
elif metodo_pagamento == '2':
    print(f'O valor a ser pago terá um desconto de 5%, ficando por R${b}.')
elif metodo_pagamento == '3':
    numero_parcelas = int(input('Em quantas parcelas? '))
    if numero_parcelas == 1:
        print(f'O valor da parcela a ser paga será de: R${valor_produto}.')
    elif numero_parcelas == 2:
        c = valor_produto / 2
        print(f'O valor a ser pago em 2 parcelas será de: R${c}.')
    else:
        print('Opção inválida! Só é possível parcelar em 1 ou 2x.')
elif metodo_pagamento == '4':
    numero_parcelas = int(input('Em quantas parcelas? '))
    if numero_parcelas >= 3:
        total = valor_produto * 1.20
        parcela = total / numero_parcelas
        print(f'O valor de cada parcela com 20% de juros será de: R${parcela}.')
    else:
        print('Para essa opção, o mínimo são 3 parcelas.')
else:
    print('Opção inválida. Por favor tente novamente.')'''

#DO PROFESSOR:
print('==== LOJAS GUANABARA ====')
preco = float(input('Preço das compras: R$'))
print('''FORMAS DE PAGAMENTO
[ 1 ] à vista dinheiro/cheque
[ 2 ] à vista cartão
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão''')
opcao = int(input('Qual é a opção? '))
if opcao == 1:
    total = preco - (preco * 10 / 100)
elif opcao == 2:
    total = preco - (preco * 5 / 100)
elif opcao == 3:
    total = preco
    parcela = total / 2
    print('Sua compra será parcelada em 2x de R${:.2f}'.format(parcela))
elif opcao == 4:
    total = preco + (preco * 20 / 100)
    totparc = int(input('Quantas parcelas? '))
    parcela = total / totparc
    print('Sua compra será parcelada em {}x de R${:.2f} COM JUROS'.format(totparc, parcela))
else:
    total = 0
    print('OPÇÃO INVÁLIDA de pagamento.Tente novamente!')
print('Sua compra de R${:.2f} vai custar R${:.2f}'.format(preco, total))

