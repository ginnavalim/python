'''print(20*'=')
print('10 TERMOS DE UMA PA')
print(20*'=')
termo1 = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))
for c in range(1, 11):
    print(termo1, end=' -> ')
    termo1 = termo1 + razao
print('ACABOU')'''

print(20*'=')
print('10 TERMOS DE UMA PA')
print(20*'=')
primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
decimo = primeiro + (10 - 1) * razao
for c in range(primeiro, decimo + razao, razao):
    print('{}'.format(c), end=' -> ')
print('ACABOU')