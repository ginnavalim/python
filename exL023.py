#num = input('Digite um número de 0 a 9999: ')
#print(f'Analisando o número {num}')
#num = num.zfill(4)
#print('Unidade: ',num[3])
#print('Dezenas: ',num[2])
#print('Centenas: ',num[1])
#print('Milhares: ',num[0])

num = int(input('Digite um número: '))
u = num % 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10
print(f'Unidade: {u}')
print(f'Dezenas: {d}')
print(f'Centenas: {c}')
print(f'Milhares: {m}')