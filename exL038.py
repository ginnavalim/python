print(20*'=')
print(' COMPARANDO NÚMEROS')
print(20*'=')
numero = int(input('Primeiro número: '))
numero2 = int(input('Segundo número: '))
if numero > numero2:
    print('O PRIMEIRO valor é o maior.')
elif numero2 > numero:
    print('O SEGUNDO valor é o maior.')
elif numero == numero2:
    print('Os dois valores são IGUAIS.')