'''while True:
    sexo = str(input('Digite seu sexo [M/F]: ')).upper().strip()
    if sexo != 'M' and sexo != 'F':
        print('Sexo invalido! Tente novamente.')
    else:
        break'''

#do professor:
sexo = str(input('Digite seu sexo [M/F]: ')).strip().upper()[0] #o 0 é só para sinalizar que deve ser pego apenas a primeira letra/digito, caso a pessoa digite Masculino ou Feminino será aceito pelo programa
while sexo not in 'MmFf':
    sexo = str(input('Dados inválidos. Por favor informe seu sexo')).strip().upper()[0]
print(f'Sexo {sexo} registrado com sucesso.')
