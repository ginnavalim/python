'''soma = 0
cont = 0
parada = False
while not parada:
    num = int(input('Digite um número inteiro [999 para parar]: '))
    if num == 999:
        parada = True
    else:
        soma += num
        cont += 1
print(f'Números digitados: {cont}')
print(f'Soma dos valores digitados: {soma}')'''

#do professor:
num = cont = soma = 0
num = int(input('Digite um número [999 para parar]: '))
while num != 999:
    soma += num
    cont += 1
    num = int(input('Digite um número [999 para parar]: '))
print(f'Você digitou {cont} números e a soma entre eles foi {soma}.')
#ele disse que está forma da qual ele fez não é a melhor solução
