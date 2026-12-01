"""
4 - Utilizando a biblioteca NumPy: (a) Crie um array 1D com os números inteiros de 10
a 50 (inclusive) com passo 5 usando `np.arange()`; (b) Eleve todos os elementos do
array ao quadrado de forma vetorizada (sem laço `for`); (c) Aplique uma filtragem por
indexação booleana para extrair apenas os valores superiores a 500.
"""

import numpy as np  # tem que baixar numpy pra rodar

array = np.arange(10, 51, 5)
print(f"Array original: {array}")

quadrados = array**2
print(f"Ao quadrado: {quadrados}")

maiores = quadrados[quadrados > 500]
print(f"Maiores que 500: {maiores}")
