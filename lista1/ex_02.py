"""
2 - Deslocamento (Shift) à Direita: Crie uma função que receba uma lista e um inteiro n.
A função deve retornar uma nova lista com os elementos deslocados n posições para a
direita. Os elementos que "saírem" do final devem reaparecer no início.
"""


def shift_direita(lista, n):
    n = n % len(lista)

    ultimos = lista[-n:]
    resto = lista[:-n]

    return ultimos + resto


# ultimos = lista[5]
# resto = lista[1, 2, 3, 4]

print(shift_direita([1, 2, 3, 4, 5], 1))
