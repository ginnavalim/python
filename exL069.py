'''maior = homens = mulheres = 0
while True:
    idade = int(input('Idade: '))
    sexo = ' '
    escolha = ' '
    while sexo not in 'MF':
        sexo = str(input('Sexo: [M/F] ')).strip().upper()[0]
    while escolha not in 'SN':
        escolha = str(input('Deseja cadastrar outro? [S/N] ')).strip().upper()[0]
    if idade >= 18:
        maior += 1
    if sexo == 'M':
        homens += 1
    if sexo == 'F' and idade < 20:
        mulheres += 1
    if escolha == 'N':
        break
print(f'Número de pessoas com mais de 18 anos: {maior}')
print(f'Número de homens cadastrados: {homens}')
print(f'Quantidade de mulheres com menos de 20 anos: {mulheres}')'''

#DO PROFESSOR:
tot18 = totH = totM20 = 0
while True:
    idade = int(input('Idade: '))
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('Sexo: [M/F] ')).strip().upper()[0]
    if idade >= 18:
        tot18 += 1
    if sexo == 'M':
        totH += 1
    if sexo == 'F' and idade < 20:
        totM20 += 1
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N]')).strip().upper()[0]
    if resp == 'N':
        break
print(f'Total de pessoas com mais de 18 anos: {tot18}')
print(f'Ao todo temos {totH} homens cadastrados')
print(f'E temos {totM20} mulheres com menos de 20 anos')
