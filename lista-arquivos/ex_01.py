"""
1 - Faça um programa para criar os arquivos a seguir:
Clientes: Cod_Cli, Nome, Endereco, Fone
Recebimentos: Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cli.
"""

arquivo_clientes = open(
    file = "clientes.txt",
    mode = "w",
    buffering = 1,
    encoding = "utf-8",
    errors = "replace"
    )

arquivo_clientes.write("Cod_Cli;Nome;Endereco;Fone\n")
arquivo_clientes.close()

#

arquivo_recebimentos = open(
    file = "recebimentos.txt",
    mode = "w",
    buffering = 1,
    encoding = "utf-8",
    errors = "replace"
    )

arquivo_recebimentos.write("Num_doc;Valor_doc;Data_Emissao;Data_Vencimento;Cod_Cli\n")
arquivo_recebimentos.close()