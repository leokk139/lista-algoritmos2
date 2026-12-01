"""
9- Escala Crítica de Plantão Médico: Um hospital fornece uma lista onde cada elemento
é uma sublista com os dias do mês em que um médico específico pode trabalhar. O
diretor quer saber qual é o dia do mês que tem a menor cobertura de profissionais.
Retorno exigido: O dia (número) com a menor quantidade de médicos
disponíveis e uma lista com os índices (IDs) dos médicos que farão plantão
nesse dia crítico.
"""


def escala_critica(disponibilidade, dias_no_mes=31):
    cobertura = {}  # chave = dia, e valor = lista de ids ds medicos

    for dia in range(1, dias_no_mes + 1):
        cobertura[dia] = []

    for id_medico in range(len(disponibilidade)):
        for dia in disponibilidade[id_medico]:
            if id_medico not in cobertura[dia]:
                cobertura[dia].append(id_medico)

    dia_critico = None
    menor = None
    for dia in cobertura:
        if menor is None or len(cobertura[dia]) < menor:
            menor = len(cobertura[dia])
            dia_critico = dia

    return dia_critico, cobertura[dia_critico]


disponibilidade = [
    [1, 2, 3, 5],
    [2, 3, 4, 5],
    [1, 3, 5],
]

dia, medicos = escala_critica(disponibilidade, dias_no_mes=5)

print(f"Dia crítico: {dia}")
print(f"Médicos de plantão: {medicos}")
