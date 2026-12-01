"""
7 - Análise de Turbulência em Voo: Os sensores de um avião registram a altitude a cada
minuto (lista de números). Uma turbulência severa é caracterizada por uma queda de
altitude maior que 500 metros em um único minuto.
    Retorno exigido: True ou False se houve turbulência severa, e a maior queda
registrada em um minuto durante todo o voo.
"""

# cada indice na lista é um minuto, e o valor desse indice é a altitude


def analise_turbulencia(lista_altitude_minuto):
    maior_queda = 0
    turbulencia_severa = False

    for i in range(0, len(lista_altitude_minuto) - 1):
        queda = lista_altitude_minuto[i] - lista_altitude_minuto[i + 1]
        if queda > maior_queda:
            maior_queda = queda
        if queda > 500:
            turbulencia_severa = True

    return turbulencia_severa, maior_queda


print(analise_turbulencia([1000, 900, 300, 350]))
print(analise_turbulencia([100, 200, 300]))
print(analise_turbulencia([1000, 800, 900]))
