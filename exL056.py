'''jovens = 0
soma = 0
idade1 = 0
for p in range(1, 5):
    nome = str(input('Digite seu nome: '))
    idade = int(input('Digite sua idade: '))
    sexo = str(input('Digite seu sexo [M/F]:')).upper()
    soma += idade
    if p == 1 and sexo == 'M':
        velho = nome
        idade1 = idade
    if sexo == 'M' and idade > idade1:
            velho = nome
            idade1 = idade
    if sexo == 'F' and idade < 20:
        jovens += 1
media = soma / 4
print(f'A média da idade do grupo: {media}.')
print(f'Nome do homem mais velho: {velho}')
print(f'Número de mulheres com menos de 20 anos: {jovens}')'''

#resolução do professor:
soma_idade = 0
media_idade = 0
maior_idade_homem = 0
nome_velho = ''
totmulher20 = 0
for p in range(1, 5):
    print('-----{}ª PESSOA-----'.format(p))
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).strip()
    soma_idade += idade
    if p == 1 and sexo in 'Mm':
        maior_idade_homem = idade
        nome_velho = nome
    if sexo in 'Mm' and idade > maior_idade_homem:
        maior_idade_homem = idade
        nome_velho = nome
    if sexo in 'Ff' and idade < 20:
        totmulher20 += 1
media_idade = soma_idade / 4
print(f'A média de idade do grupo é de {media_idade} anos.')
print(f'O homem mais velho tem {maior_idade_homem} anos e se chama {nome_velho}.')
print(f'Ao todo são {totmulher20} mulheres com menos de 20 anos.')
