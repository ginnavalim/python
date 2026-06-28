'''from random import randint
from time import sleep

cont = 0
numero = randint(0,10) #tinha errado e a atividade pedia de 0 a 10, antes estava de 0 a 5
print('-=-' * 20)
print('\033[35mVou pensar em um numero entre 0 e 10. Tente adivinhar...\033[m')
print('-=-' * 20)
n1 = int(input('Em que numero eu pensei? '))
print('PROCESSANDO...')
sleep(2)
while n1 != numero:
    print(f'Que pena! Você errou, tente novamente.')
    n1 = int(input('Em que numero eu pensei? '))
    cont += 1 #erro no contador
    print('PROCESSANDO...')
    sleep(2)
if n1 == numero:
    print('Parabéns, você acertou!')
    print(f'Quantidade de palpites: {cont}')'''

#do professor:
from random import randint
computador = randint(0,10)
print('Sou seu computador... Acabei de pensar em um número de 0 a 10.')
print('Será que você consegue adivinhar qual foi?')
acertou = False
palpites = 0
while not acertou:
    jogador = int(input('Qual é seu palpite? '))
    palpites += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais... Tente mais uma vez.')
        elif jogador > computador: #nem precisava do jogador > computador
            print('Menos... Tente mais uma vez.')
print(f'Acertou com {palpites} tentativas. Parabéns!')

'''
VERSÃO MELHORADA DO MEU PELA IA:
from random import randint
from time import sleep

numero = randint(0, 10)
cont = 0

print('-=-' * 20)
print('Vou pensar em um número entre 0 e 10. Tente adivinhar...')
print('-=-' * 20)

while True:
    n1 = int(input('Em que número eu pensei? '))
    cont += 1 # o contador no meu estava incorreto, contava apenas as vezes em que eu errava e n com o acerto

    print('PROCESSANDO...')
    sleep(1)

    if n1 == numero:
        print('Parabéns, você acertou!')
        break
    elif n1 < numero:
        print('Mais... Tente novamente.')
    else:
        print('Menos... Tente novamente.')

print(f'Quantidade de palpites: {cont}')'''
