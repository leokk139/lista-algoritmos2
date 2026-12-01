"""
1 - Média Móvel: Escreva uma função que receba uma lista de números e um número
inteiro k (tamanho da janela). A função deve retornar uma lista com as médias de cada
sublista contígua de tamanho k.
"""


def media_movel(lista: list[int | float], k: int) -> list[float]:
    if k <= 0 or k > len(lista):
        print(
            "A janela não pode ser menor ou igual à 0, e nem maior que a própria lista."
        )
        return []
    else:
        resultado: list[float] = []

        for i in range((len(lista) - k) + 1):
            janela = lista[i : i + k]
            media = sum(janela) / k
            resultado.append(media)

        return resultado


lista = []

while True:
    try:
        k = int(input("Digite o tamanho da janela: "))
        break
    except ValueError:
        print("Valor inválido! Tente novamente.")

while True:
    entrada = input("Digite um número (ou aperte Enter para terminar): ")
    try:
        if entrada == "":
            break
        else:
            lista.append(float(entrada))
    except ValueError:
        print("Valor inválido! Tente novamente.")

print(media_movel(lista, k))

# tentei fazer esse com tipagem mas muito trampo