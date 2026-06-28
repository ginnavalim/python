'''total = cont = produto = mais_barato = 0
barato = ''
while True:
    print('-' * 30)
    print('{:^30}'.format(' PRODUTO '))
    print('-' * 30)
    nome_produto = str(input('Digite o nome do produto: ')).strip()
    produto += 1
    preco_produto = float(input('Digite o valor do produto: '))
    resposta = ' '
    while resposta not in 'SN':
        resposta = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    total += preco_produto
    if produto == 1:
        mais_barato = preco_produto
        barato = nome_produto
    else:
        if preco_produto < mais_barato:
            mais_barato = preco_produto
            barato = nome_produto
    if preco_produto > 1000:
        cont += 1
    if resposta == 'N':
        print('-' * 30)
        break
print(f'Total gasto na compra: {total:.2f}')
print(f'Número de produtos que custam mais de R$1000: {cont}')
print(f'Nome do produto mais barato: {barato}')'''

#o do professor ta mais limpo
#DO PROFESSOR:
total = totmil = menor = cont = 0
barato = ''
while True:
    produto = str(input('Nome do produto: '))
    preco = float(input('Preço: R$'))
    cont += 1
    total += preco
    if preco > 1000:
        totmil += 1
    if cont == 1 or preco < menor: #ele simplificou já que os dois blocos ficariam iguais
        menor = preco
        barato = produto
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if resp == 'N':
        break
print('{:-^40}'.format('FIM DO PROGRAMA'))
print(f'O total da compra R${total:.2f}')
print(f'Temos {totmil} produtos custando mais de R$1000.00')
print(f'O produto mais barato foi {barato} que custa R${menor:.2f}')
