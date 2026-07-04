cont = ('Zero', 'Um', 'Dois', 'Três', 'Quatro', 'Cinco',
        'Seis', 'Sete', 'Oito', 'Nove', 'Dez', 'Onze',
        'Doze', 'Treze', 'Quatorze', 'Quinze', 'Dezesseis', 'Dezessete',
        'Dezoito', 'Dezenove', 'Vinte')

while True:
    num = int(input('Digite um número entre 0 a 20: '))
    if 0 <= num <= 20:
        print(f'Você digitou o número {cont[num]}')
        escolha = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        if escolha == 'N':
            break
    else:
        print('Tente novamente.', end=' ')