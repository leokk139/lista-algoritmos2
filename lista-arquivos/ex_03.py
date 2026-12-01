"""
3 - Faça um programa que inclua recebimentos no arquivo criado no Exercício 1,
devendo verificar se o cliente já se encontra cadastrado.
"""

cod_cli = input("Digite o código do cliente: ")

with open("clientes.txt", "r", encoding = "utf-8") as arquivo_clientes:
    encontrado = False
    
    for linha in arquivo_clientes: # a cada loop desce uma linha do arquivo
        partes = linha.split(";") # vira uma lista tipo [teste ; teste ; teste]
        if partes[0] == cod_cli:
            encontrado = True
            break

if encontrado == True:
    with open("recebimentos.txt", "a", encoding = "utf-8") as arquivo_recebimentos:
        i = True

        while i == True:
            print("Opção 1 - Adicionar Recebimento de Cliente\nOpção 0 - Sair")
            opcao = input("Digite uma opção: ")

            match opcao:
                case "1":
                    num_doc = input("Digite o número do documento: ")
                    valor_doc = input("Digite o valor do documento (ex: 1500.50): R$")
                    data_emissao = input("Digite a data de emissão (dd/mm/aaaa): ")
                    data_vencimento = input("Digite a data de vencimento (dd/mm/aaaa): ")
                    arquivo_recebimentos.write(f"{num_doc};{valor_doc};{data_emissao};{data_vencimento};{cod_cli}\n")

                case "0":
                    print("Salvando os dados..")
                    break

                case _:
                    print("Opção inválida!")

else:
    print("Cliente não existe!")