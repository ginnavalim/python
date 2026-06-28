n = str(input('Digite seu nome completo: ')).strip()
nome = n.split()
print('Muito prazer em te conhecer!')
print('Seu primeiro nome é: ',nome[0])
print('Seu último nome é: ',nome[len(nome)-1]) #ou:
#print('Seu último nome é: ',nome[-1])