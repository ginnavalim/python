'''numero = int(input('Digite um número para calcular seu Fatorial: '))
resultado = 1
contador = numero
print(f'Fatorial de {numero}! =', end=' ')
while contador > 0:
    print(f'{contador}', end=' ')

    if contador > 1:
        print('x', end=' ')

    resultado *= contador
    contador -= 1

print(f'= {resultado}')'''

#do professor:
#com módulo:
'''from math import factorial
n = int(input('Digite um número para calcular seu fatorial: '))
f = factorial(n)
print('O fatorial de {} é {}'.format(n, f))'''
#sem módulo
n = int(input('Digite um número para calcular seu fatorial: '))
c = n
f = 1 # para multiplicação limpa = 1, soma e subtração = 0
print('Calculando {}! ='.format(n), end=' ')
while c > 0:
    print('{}'.format(c), end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c
    c -= 1
print('{}'.format(f))
