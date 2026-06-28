cont = soma = 0
while True:
    num = int(input('Digite um número (999 para parar): '))
    if num == 999:
        break
    soma += num
    cont += 1
print(f'Números digitados: {cont}')
print(f'Resultado da soma entre os números digitados: {soma}')
