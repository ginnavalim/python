'''maior = 0
menor = 0
for pessoas in range (1, 6):
    peso = float(input(f'Qual o peso da {pessoas}ª pessoa? '))
    if pessoas == 1:
        maior = menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print(f'Maior peso: {maior}Kg.')
print(f'Menor peso: {menor}Kg.')'''

#resolução do professor:
maior = 0
menor = 0
for p in range(1, 6):
    peso = float(input(f'Peso da {p}ª pessoa: '))
    if p == 1: # a primeira pessoa é por enquanto a de maior e menor peso, pois n há outro para comparar
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print('O maior peso lido foi de {}Kg.'.format(maior))
print('O menor peso lido foi de {}Kg.'.format(menor))
