'''import random
cont = soma = 0
while True:
    num = int(input('Diga um valor: '))
    escolha = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]
    computador = random.randint(0,11)
    soma = num + computador
    if soma % 2 == 0:
        par = 'DEU PAR'
        if escolha == 'P':
            print(f'Você jogou {num} e o computador {computador}. Total de {soma} {par}.')
            cont += 1
        else:
            print('Você perdeu!')
            print(f'GAME OVER! Você venceu {cont} vezes.')
            break
    elif soma % 2 == 1:
        impar = 'DEU IMPAR'
        if escolha == 'I':
            print(f'Você jogou {num} e o computador {computador}. Total de {soma} {impar}.')
            cont += 1
        else:
            print('Você perdeu!')
            print(f'GAME OVER! Você venceu {cont} vezes.')
            break'''

#ta faltando coisa, e tem muito print repetido no meu, tenho quase ctz de que dava para otimizar melhor
#sem contar que quando o jogador pede não aparece qual o computador jogou e se foi ímpar ou par
#DO PROFESSOR:
from random import randint
v = 0
while True:
    jogador = int(input('Diga um valor: '))
    computador = randint(0, 11)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]
    print(f'Você jogou {jogador} e o computador {computador}. Total de {total} ', end='')
    print('DEU PAR' if total % 2 == 0 else 'DEU IMPAR')
    if tipo == 'P':
        if total % 2 == 0:
            print('Você VENCEU!')
            v += 1
        else:
            print('Você PERDEU!')
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print('Você VENCEU!')
            v += 1
        else:
            print('Você PERDEU!')
            break
    print('Vamos jogar novamente...')
print(f'GAME OVER! Você venceu {v} vezes.')
