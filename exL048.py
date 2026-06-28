soma = 0
cont = 0
for c in range(1, 501, 2):
    if c % 3 == 0:
        cont += 1 #dependendo da indentação pode dar um resultado diferente no {cont}
        soma += c
print(f'A soma de todos os {cont} valores solicitados é {soma}')