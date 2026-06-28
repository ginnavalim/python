n1 = int(input('Digite um número: '))
d = n1*2
t = n1*3
r = n1**(1/2)
print(f'O dobro de {n1} vale {d}.')
print(f'O triplo de {n1} vale {t}')
print(f'A raiz quadrada de {n1} vale {r:.2}')
#podia ter usado o \n tbm para quebrar as linhas ou ent
#print(f'O dobro, triplo e a raiz quadrada de {n1} são respectivamente: {d,t,r}')
#podia também além de ser feito listando cada um d, t e r já colocar as operações dentro dos {}
#a raiz quadrada também poderia ser feita assim pow(n,(1/2))