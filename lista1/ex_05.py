"""
5 - Controle de Qualidade Agrícola: Uma fazenda colhe maçãs e as classifica pelo peso
(em gramas). Você receberá a lista de pesos, o peso mínimo para exportação e o peso
máximo.
Retorno exigido: Uma lista contendo os pesos aprovados, uma segunda lista com
os pesos descartados, e a porcentagem de perda da safra (número float).
"""


def controle_agricola(lista_pesos, peso_min, peso_max):
    pesos_aprovados = []
    pesos_descartados = []
    qnt_perda_safra = 0

    for peso in lista_pesos:
        if peso >= peso_min and peso <= peso_max:
            pesos_aprovados.append(peso)
        else:
            pesos_descartados.append(peso)
            qnt_perda_safra += 1

    porc_perda_safra = (qnt_perda_safra / len(lista_pesos)) * 100

    return pesos_aprovados, pesos_descartados, porc_perda_safra


print(controle_agricola([100.50, 320.00, 200.75, 90.00, 20.97, 500.12, 270.45, 140.00], 90.00, 320.00))
