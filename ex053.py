'''frase = input('Digite uma frase: ').upper()
sem_espacos = ''
for caractere in frase:
    if caractere != ' ':
        sem_espacos = sem_espacos + caractere
invertida = sem_espacos[::-1]
print(f'O inverso de {sem_espacos} é {invertida}')
if frase == invertida:
    print('A frase digitada é um palíndromo!')
else:
    print('Esta frase é um palíndromo!')'''

#solução do professor:
frase = str(input('Digite uma frase: ')).strip().upper() #eliminou os espaços do inicio e fim, e deixou em maiúsculo
palavras = frase.split() #separou em um vetor, lista
junto = ''.join(palavras) #juntou tudo em uma única str (retirando os espaços do meio)
inverso = junto[::-1] #sem o uso do for
'''
inverso = '' #onde a str invertida fica guardada/armazenada
for letra in range(len(junto) - 1, -1, -1):
    # len(junto)-1 → último índice
    # -1 → parar antes de -1 (ou seja, até o 0)
    # -1 → passo negativo (percorrendo ao contrário)
    inverso += junto[letra]'''
print(f'O inverso de {junto} é {inverso}.')
if inverso == junto:
    print('Temos um palíndromo!')
else:
    print('A frase digitada não é um palíndromo!')
