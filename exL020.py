import random
p1 = input('Primeiro aluno: ')
p2 = input('Segundo aluno: ')
p3 = input('Terceiro aluno: ')
p4 = input('Quarto aluno: ')
l = [p1, p2, p3, p4]
random.shuffle(l)
print('A ordem de apresentação será')
print(l)
