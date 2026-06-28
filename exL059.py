'''numero1 = int(input('Digite o primeiro número: '))
numero2 = int(input('Digite mais um número: '))
fim = False
while not fim:
    print("""=== MENU PRINCIPAL ===
[1] Somar
[2] multiplicar
[3] maior
[4] novos números
[5] sair do programa""")

    escolha = int(input('Sua escolha: '))

    if escolha == 1:
        soma = numero1 + numero2
        print(f'A soma entre os números {numero1} e {numero2} é igual a {soma}.')
    elif escolha == 2:
        multiplicar = numero1 * numero2
        print(f'A multiplicação entre os números {numero1} e {numero2} é igual a {multiplicar}.')
    elif escolha == 3:
        if numero1 > numero2:
            print(f'O número {numero1} é maior que {numero2}.')
        else:
            print(f'O número {numero2} é maior que {numero1}.')
    elif escolha == 4:
        print('Informe os números novamente.')
        numero1 = int(input('Digite o primeiro número: '))
        numero2 = int(input('Digite mais um número: '))
    elif escolha == 5:
        print('Obrigado por utilizar nosso sistema! Até mais.')
        fim = True
    else:
        print('Opção inválida! Tente novamente.')'''

#do professor:
from time import sleep
n1 = int(input('Primeiro valor: '))
n2 = int(input('Segundo valor: '))
opcao = 0
while opcao != 5:
    print('''[1] somar
[2] multiplicar
[3] maior
[4] novos números
[5] sair do programa''')
    opcao = int(input('>>> Qual a sua opção? '))
    if opcao == 1:
        soma = n1 + n2
        print('A soma entre {} + {} é {}.'.format(n1, n2, soma))
    elif opcao == 2:
        produto = n1 * n2
        print('O resultado de {} x {} é {}.'.format(n1, n2, produto))
    elif opcao == 3:
        if n1 > n2:
            maior = n1
        else:
            maior = n2
        print('Entre {} e {} o maior é {}.'.format(n1, n2, maior))
    elif opcao == 4:
        print('Informe os números novamente.')
        n1 = int(input('Primeiro valor: '))
        n2 = int(input('Segundo valor: '))
    elif opcao == 5:
        print('Finalizando...')
    else:
        print('Opção inválida. Tente novamente.')
    print('=-=' * 10)
    sleep(2)
print('Fim do programa! Volte sempre!')
