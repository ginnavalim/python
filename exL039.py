import datetime

ano = int(input('Ano de nascimento: '))
agora = datetime.date.today()
ano_atual = agora.year

idade = ano_atual - ano
print(f'Quem nasceu em {ano} tem {idade} anos em {ano_atual}.')

# Cálculos principais
ano_alistamento = ano + 18
diferenca = idade - 18

if idade == 18:
    print('Você tem que se alistar IMEDIATAMENTE!')

elif idade > 18:
    print(f'Você já deveria ter se alistado há {diferenca} anos.')
    print(f'Seu alistamento foi em {ano_alistamento}.')

else:
    tempo_faltando = 18 - idade
    print(f'Ainda faltam {tempo_faltando} ano(s) para o alistamento.')
    print(f'Seu alistamento será em {ano_alistamento}.')