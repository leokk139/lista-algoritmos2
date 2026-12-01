"""
Exercício 3: Contagem Regressiva

Crie uma função recursiva que receba um número inteiro N e imprima a contagem regressiva de N até 1.
"""


def contagem_regressiva(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("n deve ser inteiro >= 0")

    if n == 0:
        return

    print(n)

    contagem_regressiva(n - 1)


contagem_regressiva(10)
