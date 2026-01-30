import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def exibir_menu():
    print('=== Exercícios de Python - Listas ===\n')
    print('1. Mostrar listas')
    print('2. Somar números ímpares de 1 a 10')
    print('3. Números de 1 a 10 em ordem decrescente')
    print('4. Tabuada')
    print('5. Sair\n')

def mostrar_listas():
    limpar_tela()
    print ('=== Mostrar Listas ===\n')

    lista_de_numeros = list(range(1, 11))
    lista_de_nomes = ['Bruno', 'Lucas', 'Cleo', 'Diana']
    lista_de_anos = [1997, 2026]

    print('Números:', lista_de_numeros)
    print('Nomes:', lista_de_nomes)
    print('Anos:', lista_de_anos)

    input('\nPressione Enter para voltar ao menu principal...')

def somar_impares():
    limpar_tela()
    print ('=== Soma dos ímpares ===\n')

    soma = 0
    for i in range(1, 11, 2):
        soma += i

    print(f'Soma dos números ímpares de 1 a 10: {soma}')
    input('\nPressione Enter para voltar ao menu principal...')

def numeros_decrescentes():
    limpar_tela()
    print ('=== Números decrescentes ===\n')

    for i in range(10, 0, -1):
        print(i)
    input('\nPressione Enter para voltar ao menu principal...')

def tabuada():
    limpar_tela()
    print ('=== Tabuada ===\n')

    try:
        numero = int(input('Digite um número: '))
        print()
        for i in range(1, 11):
            print(f'{numero} x {i} = {numero * i}')
    except:
        print('Entrada inválida!')
    input('\nPressione Enter para voltar ao menu principal...')

def escolher_opcao():
    try:
        opcao = int(input('Escolha uma opção: '))

        if opcao == 1:
            mostrar_listas()
        elif opcao == 2:
            somar_impares()
        elif opcao == 3:
            numeros_decrescentes()
        elif opcao == 4:
            tabuada()
        elif opcao == 5:
            print('Saindo do programa...')
            return False
        else:
            print('Opção inválida!\n')
            input('Pressione Enter para voltar ao menu principal...')
            return True
    except:
        print('Opção inválida!\n')
        input('Pressione Enter para voltar ao menu principal...')    
        return True
def main():
    while True:
        limpar_tela()
        exibir_menu()

        continuar = escolher_opcao()
        if continuar is False:
            break

if __name__ == '__main__':
    main()