T1 = float(input('Informe a temperatura em ºC: '))
T2 = (T1*1.8)+32 #ou T2 = 9 * T1 / 5 + 32
print(f'A temperatura de {T1}ºC corresponde a {T2}ºF!')
print(10*'-')
F = float(input('Informe a temperatura em ºF: '))
C = (F-32)/1.8
print(f'A temperatura de {F}ºF corresponde a {C}ºC!')