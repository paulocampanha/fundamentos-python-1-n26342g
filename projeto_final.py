# Nesse projeto vamos criar um sistema de cadastro
# de produtos

produtos = []

def cadastrar_produto():
    nome = input("Digite o nome do produto: ")
    produtos.append(nome)
    print("Produto cadastrado com sucesso!")

def listar_produto():
    print("--- PRODUTOS CADASTRADOS ---")

    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
    else:
        for produto in produtos:
            print(f"- {produto}")

def pesquisar_produto():
    nome = input("Digite o produto que deseja pesquisar: ")

    if nome in produtos:
        print(f"O produto '{nome}' está cadastrado.")
    else:
        print("Produto não encontrado.")

def remover_produto():
    nome = input("Digite o nome do produto que deseja remover: ")

    if nome in produtos:
        produtos.remove(nome)
        print("Produto removido com sucesso.")
    else:
        print("Produto não encontrado.")

def linha():
    print("=" * 35)

def menu():

    while True:
        print()
        linha()
        print("     SISTEMA DE PRODUTOS")
        linha()
        print(" 1 - Cadastrar produto")
        print(" 2 - Listar produtos")
        print(" 3 - Pesquisar produto")
        print(" 4 - Remover produto")
        print(" 5 - Sair")
        linha()

        opt = input("Escolha um número do MENU: ")

        if opt == "1":
            cadastrar_produto()
        elif opt == "2":
            listar_produto()
        elif opt == "3":
            pesquisar_produto()
        elif opt == "4":
            remover_produto()
        elif opt == "5":
            linha()
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida")


menu()
