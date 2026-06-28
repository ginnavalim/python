'''for n in range(1, 51): #poderia pular de 2 em 2 também ficando assim (2, 51, 2)
    if n % 2 == 0:
        print(n, end=' ') # essa bomba do end=' ' com uma str vazia serve para que a contagem siga na mesma linha
print('Acabou')'''
for n in range(2, 51, 2):
    print(n, end=' ')
print('Acabou')