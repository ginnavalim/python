soma = 0
cont = 0
for c in range(1, 7):
    numero = int(input('Digite um número: '))
    if numero % 2 == 0:
        soma += numero
        cont += 1
print(f'Você informou {cont} PARES e a soma foi {soma}.')
