from math import hypot
n1 = float(input('Comprimento do cateto oposto: '))
n2 = float(input('Comprimento do cateto adjacente: '))
h = hypot(n1,n2)
print(f'A hipotenusa vai medir {h:.2f}')