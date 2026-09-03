times = ('Palmeiras', 'Flamengo', 'Athletico-PR', 'Fluminense',
             'Bahia', 'Cruzeiro', 'Coritiba', 'Atlético-MG',
             'Red Bull Bragantino', 'Corinthians', 'São Paulo',
             'Botafogo', 'Vitória', 'Santos', 'Grêmio', 'Vasco',
             'Mirassol', 'Internacional', 'Remo', 'Chapecoense')

print(15*'-=')
print('Lista de times do Brasileirão:', times)
print(15*'-=')
print('Os 5 primeiros são:', times[0:5])
print(15*'-=')
print('Os 4 últimos são:', times[-4:]) #ou [16:19]
print(15*'-=')
print('Times em ordem alfabética:', sorted(times))
print(15*'-=')

posicao = times.index('Chapecoense')

print(f'O chapecoense está na {posicao+1}ª posição')