"""
4 - Faça um programa que exclua clientes e, consequentemente, todos os seus
recebimentos, do arquivo criado no Exercício l.
"""

cod_cli = input("Digite o código do cliente para exclusão: ")
novo_doc_clientes = []
novo_doc_recebimentos = []

with open("clientes.txt", "r", encoding = "utf-8") as arquivo_clientes:
    for linha in arquivo_clientes:
        partes = linha.strip().split(";")
        if partes[0] != cod_cli:
            novo_doc_clientes.append(linha)

with open("clientes.txt", "w", encoding = "utf-8") as arquivo_clientes:
    arquivo_clientes.writelines(novo_doc_clientes)

with open("recebimentos.txt", "r", encoding = "utf-8") as arquivo_recebimentos:
    for linha in arquivo_recebimentos:
        partes = linha.strip().split(";") # strip remove quebra de linha
        if partes[4] != cod_cli:
            novo_doc_recebimentos.append(linha)

with open("recebimentos.txt", "w", encoding = "utf-8") as arquivo_recebimentos:
    arquivo_recebimentos.writelines(novo_doc_recebimentos)