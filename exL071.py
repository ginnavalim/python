'''valor = int(input('Digite um valor: R$'))
cont50 = cont20 = cont10 = cont1 = 0
while True:
    if valor >= 50:
        nota50 = 50
        cont50 += 1
        valor -= nota50
    if valor < 50:
        if valor >= 20:
            nota20 = 20
            cont20 += 1
            valor -= nota20
    if valor < 20:
        if valor >= 10:
            nota10 = 10
            cont10 += 1
            valor -= nota10
    if valor < 10:
        if valor >= 1:
            nota1 = 1
            cont1 += 1
            valor -= nota1
    if valor == 0:
        break
print(f'Número de notas de 50: {cont50}')
print(f'Número de notas de 20: {cont20}')
print(f'Número de notas de 10: {cont10}')
print(f'Número de notas de 1: {cont1}')'''

#DO PROFESSOR:
print('=' * 30)
print('{:^30}'.format('BANCO CEV'))
print('=' * 30)
valor = int(input('Que valor você quer sacar? R$'))
total = valor
ced = 50
totced = 0
while True:
    if total >= ced:
        total -= ced
        totced += 1
    else:
        if totced > 0:
            print(f'Total de {totced} cédulas de R${ced}')
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1
        totced = 0
        if total == 0:
            break
print('=' * 30)
print('Volte sempre ao BANCO CEV! Tenha um bom dia!')
