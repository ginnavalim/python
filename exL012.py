n1 = float(input('Qual é o preço do produto: R$'))
d = n1*(5/100) #podia ser simplesmente: novo = preço - (preço * 5 / 100)
pd = n1-d
print(f'O produto que custava R${n1:.2f}, na promoção com desconto de 5% vai custar R${pd:.2f}')