"""
4 - Merge de Listas Ordenadas: Desenvolva uma função que receba duas listas que já
estão ordenadas de forma crescente. A função deve retornar uma única lista contendo
todos os elementos de ambas, também ordenada. Não é permitido concatenar e aplicar
algoritmo de ordenação depois.
"""


def ordenacao(lista1, lista2):
    resultado = [] # lista que vai armazenar os elementos ordenados das duas listas
    i = 0 # indice pra ler a lista 1
    j = 0 # indice pra ler a lista 2

    while i < len(lista1) and j < len(lista2): # enquanto ainda houver elementos nas duas listas, se uma das listas chega no fim
    # a comparação acaba
        if lista1[i] < lista2[j]: # se o indice 0 da lista 1 for menor que o da lista 2
            resultado.append(lista1[i]) # adiciona o indice 0 da lista 1 na lista resultado
            i += 1 # vai pro próximo indice

        else: # caso o indice 0 da lista 1 for maior
            resultado.append(lista2[j]) # adiciona o indice 0 da lista 2 na lista resultado
            j += 1 # vai pro próximo indice

    resultado += lista1[i:] # adiciona os elementos a partir do ultimo
    resultado += lista2[j:] # mesma coisa (se algum dos dois não tiver mais elementos, não adiciona nada)

    return resultado


# print(ordenacao([1, 2, 3], [4, 5, 6]))
# print(ordenacao([1, 3, 5], [2, 4]))
print(ordenacao([1, 5, 12], [2, 13]))


# ------------
# > com sorted:
# ------------


# def ordenacao(lista1, lista2):
#     return sorted(lista1 + lista2)


# print(ordenacao([1, 5, 12], [2, 13]))