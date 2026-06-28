import random
from time import sleep
n = random.randint(0,5)
print('-=-' * 20)
print('\033[35mVou pensar em um numero entre 0 e 5. Tente adivinhar...\033[m')
print('-=-' * 20)
n1 = int(input('Em que número eu pensei? '))
print('PROCESSANDO...')
sleep(2)
if n1 == n:
    print('Parabéns, você acertou!')
else:
    print(f'Que pena! o número em que pensei foi {n}, tente novamente')