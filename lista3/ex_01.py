"""
1 - Escreva um programa em Python que solicite ao usuário a quantidade N de números
inteiros que deseja cadastrar. Construa uma lista vazia e preencha-a dinamicamente em
tempo de execução utilizando o método append(). Em seguida, percorra a lista e exiba:
(a) o maior e o menor valor digitados; (b) a média aritmética dos elementos; e (c) a
quantidade de números pares
"""

num = int(input("Quantidade de números: "))
numeros = []

for i in range(num):
    numero = int(input(f"Número {i + 1}: "))
    numeros.append(numero)

maior = numeros[0]
menor = numeros[0]
soma = 0
pares = 0

for numero in numeros:
    if numero > maior:
        maior = numero
    if numero < menor:
        menor = numero
    soma += numero
    if numero % 2 == 0:
        pares += 1

media = soma / num

print(f"Maior valor: {maior}")
print(f"Menor valor: {menor}")
print(f"Média: {media:.2f}")
print(f"Quantidade de pares: {pares}")
