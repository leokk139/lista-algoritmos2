"""
Crie um sistema de cadastro de alunos utilizando dicionários em Python.
Para cada aluno, o sistema deverá armazenar seu nome e quatro notas.

O sistema deverá apresentar um menu de opções
para que o usuário possa realizar as seguintes operações:

-Adicionar um aluno: permitir que o usuário cadastre um novo aluno,
informando seu nome e suas quatro notas.
-Remover um aluno: permitir que o usuário escolha e remova um aluno já cadastrado.
-Calcular a média de todos os alunos: exibir a média das notas de cada aluno cadastrado.
-Identificar o aluno com a maior média: informar o nome do aluno que possui a maior média.
-Exibir todos os alunos: imprimir o nome, as quatro notas e a média de cada aluno cadastrado.
-Sair do sistema: disponibilizar uma opção para encerrar a execução do programa.

O programa deverá continuar apresentando o menu e permitindo novas operações até que o usuário escolha a opção de sair.
"""

alunos = {} # chave é o nome e valor é a lista com 4 notas

while True:
    print("1 - Adiciona aluno")
    print("2 - Remove aluno")
    print("3 - Calcula média de todos")
    print("4 - Aluno com maior média")
    print("5 - Exibe todos os alunos")
    print("0 - Sair")
    opcao = input("Escolha uma opcao acima: ")

    if opcao == "1":
        nome = input("Nome: ")
        notas = []
        for i in range(4):
            nota = float(input(f"Nota {i + 1}: "))
            notas.append(nota)
        alunos[nome] = notas
        print("Aluno cadastrado!")

    elif opcao == "2":
        nome = input("Nome do aluno a remover: ")
        if nome in alunos:
            del alunos[nome]
            print("Aluno removido!")
        else:
            print("Aluno não encontrado!")

    elif opcao == "3":
        for nome in alunos:
            media = sum(alunos[nome]) / 4
            print(f"{nome} - média: {media:.2f}")

    elif opcao == "4":
        if len(alunos) == 0:
            print("Nenhum aluo cadastrado!")
        else:
            melhor_nome = ""
            melhor_media = -1
            for nome in alunos:
                media = sum(alunos[nome]) / 4
                if media > melhor_media:
                    melhor_media = media
                    melhor_nome = nome
            print(f"Maior média: {melhor_nome} - {melhor_media:.2f}")

    elif opcao == "5":
        for nome in alunos:
            media = sum(alunos[nome]) / 4
            print(f"Nome: {nome}")
            print(f"Notas: {alunos[nome]}")
            print(f"Média: {media:.2f}")

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")