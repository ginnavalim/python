'''resposta = 'S'
soma = maior = menor = cont = 0
while resposta == 'S':
    num = int(input('Digite um número: '))
    resposta = str(input('Quer continuar? [S/N]: ')).upper().strip()[0]
    soma += num
    cont += 1
    if cont == 1:
        maior = num
        menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
media = soma / cont
print(f'A média entre os valores digitados é {media:.2f}.')
print(f'O maior e menor números são: {maior} e {menor}.')'''

#do professor:
resp = 'S'
soma = quant = media = maior = menor = 0
while resp in 'Ss':
    num = int(input('Digite um número: '))
    soma += num
    quant += 1
    if quant == 1:
        maior = num
        menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    resp = str(input('Quer continuar? [S/N]: ')).upper().strip()[0]
media = soma / quant
print('Você digitou {} números e a média foi {}'.format(quant, media))
print('O maior valor foi {} e o menor foi {}'.format(maior, menor))
