'''from datetime import date

atual = date.today().year
maiores = 0
menores = 0

for pessoa in range(1, 8):
    nasc = int(input(f'Ano de nascimento da {pessoa}ª pessoa: '))
    idade = atual - nasc

    if idade >= 18:
        maiores += 1
    else:
        menores += 1

print(f'Maiores de idade: {maiores}')
print(f'Menores de idade: {menores}')'''

#resolução do professor:
from datetime import date
atual = date.today().year
totmaior = 0
totmenor = 0
for pess in range(1,8):
    nasc = int(input(f'Em que ano a {pess}ª pessoa nasceu? '))
    idade = atual - nasc
    if idade >= 21:
        totmaior += 1
    else:
        totmenor += 1
print(f'Ao todo tivemos {totmaior} pessoas maiores de idade.')
print(f'E também tivemos {totmenor} pessoas menores de idade.')
