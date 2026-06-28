D = float(input('Digite a distância da viagem em Km: '))
if D <=200:
    p1 = D * 0.5
    print(f'O custo da passagem será de: R${p1:.2f}')
else:
    p2 = D * 0.45
    print(f'O valor da passagem será de: R${p2:.2f}')