"""
10 - Decodificador de Sinais de Satélite: Um satélite envia pacotes de dados como uma
lista de bits (0s e 1s). Um pacote de informação válido é sempre sinalizado pelo padrão
exato de um 1 seguido imediatamente por dois 0s.
Retorno exigido: O número total de pacotes válidos detectados e uma lista de
índices marcando onde cada pacote válido começa.
"""


def decodificar_sinais(bits):
    indices = []

    for i in range(len(bits) - 2):
        if bits[i] == 1 and bits[i + 1] == 0 and bits[i + 2] == 0:
            indices.append(i)

    return len(indices), indices


# bits = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
bits = [1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0]
total, indices = decodificar_sinais(bits)

print(f"Total de pacotes validos: {total}")
print(f"Índices de início: {indices}")
