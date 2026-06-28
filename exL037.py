numero_inteiro = int(input('Digite um número: '))
base_conversao = int(input('Escolha a base de conversão (1 para binário, 2 para octal e 3 para hexadecimal): '))

binario = bin(numero_inteiro)[2:]
octal = oct(numero_inteiro)[2:]
hexadecimal = hex(numero_inteiro)[2:]
# coloquei o [2:] que serve para retirar os prefixos que indicam a base do número
# 0b - binário     (base 2)
# 0o - octal       (base 8)
# 0x - hexadecimal (base 16)

if base_conversao == 1:
    print(f'A conversão para binário de {numero_inteiro} é igual a {binario}.')
elif base_conversao == 2:
    print(f'A conversão para octal de {numero_inteiro} é igual a {octal}.')
elif base_conversao == 3:
    print(f'A conversão para hexadecimal de {numero_inteiro} é igual a {hexadecimal}.')
else:
    print('Opção invalida! Tente novamente.')