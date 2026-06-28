renda = float(input('Digite seu \033[35msalário\033[m: '))
if renda>1250:
    a = renda * 1.1
    print(f'Com acréscimo de \033[32m10%\033[m seu salário será de: R${a:.2f}')
else:
    b = renda * 1.15
    print(f'Com acréscimo de \033[32m15%\033[m seu salário será de: R${b:.2f}')