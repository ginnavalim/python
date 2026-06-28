'''print(10 * '-=')
print('10 TERMOS DE UMA PA')
print(10 * '-=')
primeiro = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))
c = 0
while c < 9:
    print(primeiro, end=' -> ')
    c += 1
    primeiro += razao
print(primeiro)
print('Acabou')'''

#do professor:
print('Gerador de PA')
print('-=' * 10)
primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão da PA: '))
termo = primeiro
cont = 1
while cont <= 10:
    print('{} -> '.format(termo), end='')
    termo += razao
    cont += 1
print('FIM')

# ================== COMPARAÇÃO COM O CÓDIGO DO PROFESSOR ==================
# Diferenças principais:
#
# 1. No meu código, eu uso a variável "primeiro" para calcular os próximos termos,
#    enquanto o professor usa uma variável separada ("termo").
#    -> Isso é melhor porque mantém o valor original guardado e evita confusão.
#
# 2. Eu usei "c < 9" para ajustar a quantidade de termos,
#    enquanto o professor usa "cont <= 10".
#    -> O método do professor é mais claro e não precisa de ajustes manuais.
#
# 3. No meu código, parte da impressão acontece fora do while,
#    enquanto no código do professor tudo acontece dentro do loop.
#    -> Isso evita erros como imprimir valores a mais.
#
# 4. O código do professor é mais organizado, separando:
#    - valor inicial (primeiro)
#    - cálculo (termo)
#    - controle do loop (cont)
#
# Conclusão:
# Meu código funciona, mas o do professor é mais limpo, organizado
# e segue melhores práticas de programação.
# ==========================================================================
