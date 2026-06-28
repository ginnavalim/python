#cdd = input('Digite uma cidade: ').split() #o split transforma em lista, por isso adicionar cdd.upper() n funciona, pq n é um str e sim lista
#print('O nome desta cidade começa com SANTO?', 'Santo' in cdd[0])

cid = str(input('Em que cidade você nasceu? ')).strip()
print(cid[:5].upper() == 'SANTO')