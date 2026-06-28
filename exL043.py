peso = float(input('Digite o seu peso: '))
altura = float(input('Digite sua altura: '))

calculo_imc = peso / (altura * altura)

print(f'Seu IMC é {calculo_imc:.1f}.')

if calculo_imc < 18.5:
    print('Abaixo do peso.')
elif calculo_imc < 25:
    print('Peso ideal.')
elif calculo_imc < 30:
    print('Sobrepeso.')
elif calculo_imc < 40:
    print('Obesidade.')
else:
    print('Obesidade Mórbida.')