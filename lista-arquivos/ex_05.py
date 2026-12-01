"""
5 - Faça um programa que altere o cadastro de clientes do Exercício 1. O usuário deve
informar o código do cliente que será alterado.
"""

cod_cli = input("Digite o código do cliente para alteração: ")
novo_doc_clientes = []
encontrado = False

with open("clientes.txt", "r", encoding = "utf-8") as arquivo_clientes:
    for linha in arquivo_clientes:
        partes = linha.strip().split(";")

        if partes[0] == cod_cli:
            encontrado = True

            print("\n---Dados atuais do cliente---")
            print(f"Nome: {partes[1]}")
            print(f"Endereço: {partes[2]}")
            print(f"Fone: {partes[3]}")

            print("\nDigite os novos dados (aperte Enter para manter o atual)")
            nome = input("Digite o novo nome e sobrenome: ")
            endereco = input("Digite o novo endereço (cidade e sigla do estado): ")
            fone = input("Digite o novo número (xx) xxxxx-xxxx: ")

            # se o usuario nao digitou nada fica o valor antigo
            if nome == "":
                nome = partes[1]
            if endereco == "":
                endereco = partes[2]
            if fone == "":
                fone = partes[3]

            novo_doc_clientes.append(f"{cod_cli};{nome};{endereco};{fone}\n")
        else:
            novo_doc_clientes.append(linha)

if encontrado == True:
    with open("clientes.txt", "w", encoding = "utf-8") as arquivo_clientes:
        arquivo_clientes.writelines(novo_doc_clientes)
    print("\nCliente alterado com sucesso!")

else:
    print("Clente não existe!")