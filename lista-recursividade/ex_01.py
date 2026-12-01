"""
Exercício 1: Soma Recursiva de Lista

Escreva uma função recursiva que receba uma lista de números inteiros
e retorne a soma de todos os seus elementos sem utilizar o comando 'sum()' nem laços 'for/while'.
"""


def recursiva(lista):
    if lista == []:
        return 0
    else:
        return lista[0] + recursiva(
            lista[1:]
        )  # indice 0 é o unico elemento lido e separado pela função,
    # enquanto o [1:] é o resto que ela ainda vai ler depois de separar o primeiro indice 0,
    # e o próximo da lista se tornará o 2° indice 0 e assim vai até a lista esvaziar


print(recursiva([10, 5, 5]))
