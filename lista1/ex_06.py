"""
6 - Sistema de Alerta de Manutenção de Frota: Um ônibus transmite diariamente a
quilometragem percorrida. Você receberá uma lista com esses trajetos diários e o limite
de quilometragem para a revisão do motor.
    Retorno exigido: A quilometragem total acumulada, o dia (índice da lista) em
que o limite foi ultrapassado, e um booleano (True ou False) indicando se o
ônibus precisa ser recolhido imediatamente.
"""


def alerta_manutencao(lista_trajetos, limite_km):
    km_total = 0

    for i, dia in enumerate(lista_trajetos):
        km_total += dia
        if km_total > limite_km:
            recoleta = True
            return km_total, i, recoleta

    if km_total <= limite_km:
        recoleta = False
        return km_total, None, recoleta


print(alerta_manutencao([500, 400, 500, 170, 190, 200, 210], 1000))  # True
print(alerta_manutencao([100, 100, 100, 100, 100, 100, 100], 1000))  # False
