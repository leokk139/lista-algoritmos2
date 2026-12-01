"""
3 - O sistema do caixa gera um recibo na forma de uma lista de tuplas (codigo_produto,
quantidade, preco_unitario).
Você deve multiplicar valores internos da tupla para criar dados novos (valor total do
item), acumular um montante geral e guardar o registro do maior valor calculado.
Retorno Exigido: O valor total da compra e uma tupla (codigo_produto,
valor_total_do_item) representando exclusivamente o item que teve o maior custo
absoluto na nota fiscal.
Na Main: Monte uma lista de tuplas representando o "carrinho" de um cliente com 3 ou
mais itens diferentes. Execute a função recebendo os retornos e imprima no terminal o
valor total da nota fiscal (formatado com R$ e duas casas decimais) e os detalhes do
produto que saiu mais caro na conta final.
"""


def calcular_recibo(recibo):
    total = 0
    item_mais_caro = None

    for codigo, quantidade, preco in recibo:
        valor_item = quantidade * preco
        total += valor_item

        if item_mais_caro is None or valor_item > item_mais_caro[1]:
            item_mais_caro = (codigo, valor_item)

    return total, item_mais_caro


carrinho = [
    (101, 2, 5.50),
    (102, 1, 32.90),
    (103, 4, 7.25),
    (104, 3, 12.00),
]

total, mais_caro = calcular_recibo(carrinho)

print(f"Total da nota fiscal: R$ {total:.2f}")
print(f"Item mais caro: código {mais_caro[0]} - R$ {mais_caro[1]:.2f}")
