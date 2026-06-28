print('-=' * 12)
print('Sequência de Fibonacci')
print('-=' * 12)
numero = int(input('Quantos elementos você quer mostrar? '))
termo1 = 0
termo2 = 1
cont = 3
print(f'{termo1} -> {termo2} -> ', end='')
while cont <= numero:
    termo3 = termo1 + termo2
    print(f'{termo3} -> ', end='')
    termo1 = termo2
    termo2 = termo3
    cont +=1
print('FIM')
