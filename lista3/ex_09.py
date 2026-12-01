"""
9 - Desenvolva um programa completo em Python nativo para controle de estoque de
uma empresa. Utilize duas listas paralelas: `produtos` (strings) e `quantidades`
(inteiros). Implemente um menu interativo dentro de um laço `while` com as opções: 1.
Cadastrar Produto; 2. Listar Estoque; 3. Atualizar Quantidade; 4. Excluir Produto; 5.
Sair. Garantir a integridade dos índices sincronizados entre as duas listas.
"""

produtos = []
quantidades = []

i = True

while i == True:
    print("1 - Cadastrar Produto")
    print("2 - Listar Estoque")
    print("3 - Atualizar Quantidade")
    print("4 - Excluir Produto")
    print("5 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do produto: ")
        if nome in produtos:
            print("Produto já cadastrado.")
        else:
            quantidade = int(input("Quantidade: "))
            produtos.append(nome)
            quantidades.append(quantidade)
            print("Produto cadastrado!")

    elif opcao == "2":
        if len(produtos) == 0:
            print("Estoque vazio.")
        else:
            for i in range(len(produtos)):
                print(f"{i + 1}. {produtos[i]} - {quantidades[i]} unidades")

    elif opcao == "3":
        nome = input("Nome do produto: ")
        if nome in produtos:
            indice = produtos.index(nome)
            quantidades[indice] = int(input("Nova quantidade: "))
            print("Quantidade atualizada!")
        else:
            print("Produto não encontrado.")

    elif opcao == "4":
        nome = input("Nome do produto a excluir: ")
        if nome in produtos:
            indice = produtos.index(nome)
            produtos.pop(indice)
            quantidades.pop(indice)
            print("Produto excluído!")
        else:
            print("Produto não encontrado.")

    elif opcao == "5":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
