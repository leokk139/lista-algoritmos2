"""
3 - Concatenação Alternada: Desenvolva uma função que receba duas listas (de
tamanhos possivelmente diferentes) e retorne uma única lista intercalando os elementos
de ambas até o fim da menor, adicionando o restante da maior ao final.
"""


def alternada(lista1, lista2):  # função recebendo dois parâmetros que são duas listas
    resultado = (
        []
    )  # variável que vai armazenar a nova lista com os elementos alternados
    lista_menor = min(len(lista1), len(lista2))  # variável que usa len pra
    # considerar a menor lista, pois a concatenação para quando a lista menor acabar
    # como a menor lista tem 2 elementos, então lista_menor = 2 elementos

    for i in range(lista_menor):  # for lendo somente a lista menor
        resultado.append(lista1[i])  # adicionando os elementos da lista 1
        resultado.append(lista2[i])  # adicionando os elementos da lista 2

        # resultado = [1, 4, 2, 5] e falta o 3

    resultado += lista1[
        lista_menor:
    ]  # como lista_menor = 2 elementos (indices 0 e 1), essa linha adiciona
    # todos os elementos que não foram lidos a partir do indice 2
    resultado += lista2[
        lista_menor:
    ]  # mesma coisa, mas o indice 2 e em diante não tem nenhum elemento, nao adiciona nada

    return resultado  # retorna a lista nova depois de todas as alterações


print(alternada([1, 2, 3], [4, 5]))
# print(alternada([4, 5], [1, 2, 3]))
# print(alternada([], [1, 2, 3]))
