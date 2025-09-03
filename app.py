import os

restaurantes = [{'nome': 'Praça', 'Categoria': 'Japonesa', 'ativo': False},
                {'nome': 'Pizza Suprema', 'Categoria': 'Pizza', 'ativo': True},
                {'nome': 'Cantina Italiana', 'Categoria': 'italiano', 'ativo': False}]


def exibir_nome_do_programa():
    '''Essa Função mostra o nome do projeto no menu principal'''

    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗
╚█████╗░███████║██████╦╝██║░░██║██████╔╝
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝

███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
█████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░

""")


def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante ')
    print('4. Sair\n')


def finalizar_app():

    exibir_subtitulo('Finalizando o app')


def voltar_ao_menu_principal():
    input('\nPressione uma tecla para voltar ao menu  ')
    main()


def opcao_invalida():
    print('Opção Inválida!\n')
    voltar_ao_menu_principal()


def exibir_subtitulo(texto):
    
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastrar_novo_restaurante():
    '''Essa Função é responsável por cadastrar um novo restaurante'''
    exibir_subtitulo('Cadastro de novos restaurantes...')

    nome_do_restaurante = input(
        'Digite o nome do restaurante que deseja cadastrar: ')
    Categoria = input(
        'Digite o nome da categoria do restaurante {}: '.format(nome_do_restaurante))

    dados_restaurante = {'nome': nome_do_restaurante,
                         'Categoria': Categoria, 'ativo': False}
    restaurantes.append(dados_restaurante)
    print('\nO restaurante {} foi cadastrado com sucesso!\n'.format(
        nome_do_restaurante))
    voltar_ao_menu_principal()


def listar_restaurantes():
    '''Essa Função Monstra a lista de restaurantes que foram adicionados '''
    exibir_subtitulo('Listando Restaurantes...')

    print('{} | {} | {}'.format('Nome do restaurante'.ljust(
        22), 'Categoria'.ljust(20), 'Status'))

    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['Categoria']
        ativo = 'ativado'if restaurante['ativo'] else 'desativado'
        print(
            '- {} | {} | {}'.format(nome_restaurante.ljust(20), categoria.ljust(20), ativo))

    voltar_ao_menu_principal()


def alternar_estado_do_restaurante():
    '''Altera o estado do restaurante mostrando se o tal foi ativado ou não'''
    exibir_subtitulo('Alterando estado do restaurante...')
    nome_restaurante = input(
        'Digite o nome do restaurante que deseja alternar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = 'O restaurante {} foi ativado com sucesso '.format(
                nome_restaurante) if restaurante['ativo'] else 'O restaurante {} foi desativado com sucesso '.format(nome_restaurante)
            print(mensagem)

    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')

    voltar_ao_menu_principal()


def escolher_opcao():
    '''Lista aos usuários o que o programa tem a oferecer '''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_do_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()


def main():
    '''Função Principal que define a ordem das execuções das outras funções'''
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()


if __name__ == '__main__':
    main()
