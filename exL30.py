n = int(input('Digite um número: '))
p = n % 2 == 0
if p:
    print(f'{n} é PAR')
else:
    print(f'{n} é ÍMPAR')