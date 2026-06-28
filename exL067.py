'''while True:
    num = int(input('Digite um número para ver sua tabuada: '))
    if num < 0:
        break
    for c in range(1, 11):
        print(f'{num} x {c} = {num * c}')'''

'''while True:
    num = int(input('Digite um número para ver sua tabuada: '))
    if num < 0:
        break

    cont = 1
    while cont <= 10:
        print(f'{num} x {cont} = {num * cont}')
        cont += 1'''

#DO PROFESSOR:
while True:
    n = int(input('Quer ver a tabuada de qual valor? '))
    if n < 0:
        break
    print('-' * 30)
    for c in range(1, 11):
        print(f'{n} x {c} = {n * c}')
    print('-' * 30)
print('Programa tabuada encerrado. Volte sempre!')
