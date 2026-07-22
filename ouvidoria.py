'''
OUVIDORIA

REQUISITOS CUMPRIDOS:
- LISTAR, REGISTRAR, PESQUISAR, ATUALIZAR, REMOVER, TOTAL, SAIR   [X]
- USO DE LISTAS, FOR, WHILE, RANGE, E MENU INTERATIVO             [X]

'''

# VARIAVEIS DE CONTROLE
reclamacoes = []

lista_do_menu = [
    "\n=== OUVIDORIA DE RECLAMAÇÕES ===",
    "1 - Listar reclamações",
    "2 - Registrar reclamação",
    "3 - Pesquisar reclamação",
    "4 - Atualizar reclamação",
    "5 - Remover reclamação",
    "6 - Total de reclamações",
    "7 - Sair"
]

lista_de_nomes = []

while True:
    # MOSTRAR MENU
    for item in lista_do_menu:
        print(item)

    # PEGAR OPÇÃO DO USUARIO
    opcao = input("\nDigite a sua opção: ")

    # LISTAR RECLAMAÇÕES
    if opcao == "1":
        # CRIAÇÃO DE PROTOCOLO
        if len(reclamacoes) > 0:
            print("\nLista de Reclamações")
            # USO DO RANGE
            for i in range(len(reclamacoes)):
                print(f"{i + 1} - {lista_de_nomes[i]} - {reclamacoes[i]}")
        else:
            print("Não existem reclamações a serem exibidas.")

    # REGISTRAR/INSERIR RECLAMAÇÕES
    elif opcao == "2":
        nome = input('Digite seu nome: ')
        nova = input("Digite a reclamação: ")
        reclamacoes.append(nova)
        lista_de_nomes.append(nome)
        print("\nReclamação inserida com sucesso!\n")

    # PESQUISAR RECLAMAÇÕES POR PROTOCOLO
    elif opcao == "3":
        codigo = int(input("\nDigite o número do protocolo: "))

        if codigo >= 1 and codigo <= len(reclamacoes):
            print(f"\nReclamação de {lista_de_nomes[codigo - 1]}: ", reclamacoes[codigo - 1])
        else:
            print("Código inválido!")

    # ATUALIZAR RECLAMAÇÕES
    elif opcao == "4":
        if len(reclamacoes) == 0:
            print("\nNão há reclamações para alterar.\n")
        else:
            for i in range(len(reclamacoes)):
                print(f"{i + 1} - {lista_de_nomes[i]} - {reclamacoes[i]}")
            posicao = int(input("Digite o número da reclamação que deseja alterar: "))
            if posicao >= 1 and posicao <= len(reclamacoes):
                nova = input("Digite a nova reclamação: ")
                reclamacoes[posicao - 1] = nova
                print("\nReclamação alterada com sucesso!\n")
            else:
                print("\nProtocolo de reclamação inválido.\n")

    # REMOVER RECLAMAÇÕES
    elif opcao == "5":
        codigo = int(input("\nDigite o código do protocolo: "))

        if codigo >= 1 and codigo <= len(reclamacoes):
            reclamacoes.pop(codigo - 1)
            print("\nReclamação removida com sucesso!")
        else:
            print("\nProtocolo de reclamação inválido.\n")

    # TOTAL
    elif opcao == "6":
        print("\nTotal de reclamações:", len(reclamacoes))

    # SAIR
    elif opcao == "7":
        print("\nObrigado por usar o app.")
        break

    if (int(opcao) >= 8 or int(opcao) <= 0):
        print("Opção Invalida!")
