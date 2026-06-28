frase = str(input('Digite uma frase: ')).strip().upper()
print('A letra A aparece', frase.count('A'))
print('A primeira letra A apareceu na posição', frase.find('A')+1) #+1 pq quem contar a posição vai começar a contar do 1 e não do 0 zero como o programa
print('A última letra A apareceu na posição', frase.rfind('A')+1)