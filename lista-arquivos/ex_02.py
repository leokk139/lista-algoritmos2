"""
2 - Faça um programa para cadastrar clientes no arquivo criado no Exercício 1.
"""

arquivo_clientes = open(
    file = "clientes.txt",
    mode = "a",
    buffering = 1,
    encoding = "utf-8",
    errors = "replace"
)

i = True

while i == True:
    print('Digite 1 para cadastro de cliente.\nDigite 0 para sair.\n ')
    opcao = input('Digite uma opção: ')

    match opcao:
        case "1":
            print("\n---Tela Cadastro de Cliente---")
            cod_cli = input('Digite um código pro cliente: ')
            nome = input('Digite o nome e sobrenome do cliente: ')
            endereco = input('Digite o endereço do cliente (cidade e sigla do estado): ')
            fone = input('Digite o número do cliente (xx) xxxxx-xxxx: ')
            arquivo_clientes.write(f"{cod_cli};{nome};{endereco};{fone}\n")

        case "0":
            print("\nSalvando os dados..")
            break

        case _:
            print("\nOpção inválida!")

arquivo_clientes.close()