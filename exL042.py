print('É possível formar um triângulo com os lados medindo...')
l1 = int(input('Digite a medida de um lado: '))
l2 = int(input('Digite outra medida: '))
l3 = int(input('Digite outra medida: '))
if l1+l2>l3 and l1+l3>l2 and l2+l3>l1:
    print('\033[32mSim\033[m é possível formar um triângulo')
else:
    print('\033[31mNão\033[m é possível formar um triângulo')

print(26*'=')
print('CLASSIFICAÇÃO DO TRIÂNGULO:')
if l1 == l2 == l3:
    print('É um triângulo EQUILÁTERO (todos os lados iguais).')
elif l1 != l2 != l3:
    print('É um triângulo ESCALENO (todos os lados diferentes).')
else:
    print('É um triângulo ISÓSCELES (dois lados iguais, um diferente).')
'''
NÃO HÁ NECESSIDADE, pois, se o triângulo não é equilátero e nem isósceles ele só pode ser escaleno.
elif l1 == l2 or l1 == l3 or l2 == l3:
    print('É um triângulo ISÓSCELES (dois lados iguais, um diferente).')'''

