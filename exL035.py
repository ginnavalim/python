print('É possível formar um triângulo com os lados medindo...')
l1 = int(input('Digite a medida de um lado: '))
l2 = int(input('Digite outra medida: '))
l3 = int(input('Digite outra medida: '))
if l1+l2>l3 and l1+l3>l2 and l2+l3>l1:
    print('\033[32mSim\033[m é possível formar um triângulo')
else:
    print('\033[31mNão\033[m é possível formar um triângulo')