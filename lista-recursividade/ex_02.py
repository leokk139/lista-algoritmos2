"""
Exercício 2: Cálculo de Potência (a^b)

Implemente uma função recursiva 'potencia(base, expoente)'
para calcular a^b para expoentes inteiros >= 0 sem utilizar o operador de potência '**'.
"""


def potencia(base, expoente):
    if expoente < 0:
        return "Digite igual ou acima de 0."
    elif expoente == 0:
        return 1
    elif expoente == 1:
        return base
    else:
        return base * potencia(base, expoente - 1)
        # 1°: 2 * potencia(2, 3 - 1) > guardou 2 e espera
        # 2°: 2 * potencia(2, 2 - 1) > guardou 2 e espera
        # 3°: potencia(2, 1) > retorna a base que é 2
        # 4°: na volta dá 2 * 2 * 2 = 8

print(potencia(2, 3))
