D = int(input("Quantos dias alugados? "))
Km = float(input("Quantos km rodados? "))
P = 60*D + 0.15*Km
print(f'O total a pagar é de {P:.2f}')