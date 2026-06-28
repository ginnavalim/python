v = int(input('Digite a velocidade do carro: '))
multa = (v - 80) * 7
if v > 80:
    print(f'Você foi multado! a multa terá o custo de R${multa:.2f}')
print('Tudo certo! você está dentro do limite de velocidade')