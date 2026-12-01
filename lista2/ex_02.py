"""
2 - Um serviço de streaming tem seu catálogo representado por uma lista de tuplas
(titulo_filme, ano_lancamento, genero, avaliacao_usuarios). Você também receberá
como parâmetro um genero_alvo (string) e uma nota_corte (float).
Você deve extrair dados com base em múltiplos parâmetros de entrada e encontrar o
"menor valor" (mais antigo) dentro de um subconjunto específico.
Retorno Exigido: Uma lista apenas com os títulos dos filmes que batem com o gênero
alvo e possuem nota igual ou superior ao corte, e uma tupla com o (titulo_filme,
ano_lancamento) do filme mais antigo dessa lista filtrada.
Na Main: Construa uma lista estática com pelo menos 4 filmes misturando gêneros e
notas. Defina variáveis para o seu gênero alvo e sua nota de corte. Invoque a função e
imprima a lista final de filmes aprovados, seguida de uma mensagem informando qual é
o filme mais antigo dentre os que foram filtrados.
"""


def filtrar_filmes(catalogo, genero_alvo, nota_corte):
    titulos = []
    mais_antigo = None

    for titulo, ano, genero, nota in catalogo:
        if genero == genero_alvo and nota >= nota_corte:
            titulos.append(titulo)
            if mais_antigo is None or ano < mais_antigo[1]:
                mais_antigo = (titulo, ano)

    return titulos, mais_antigo


catalogo = [
    ("Matrix", 1999, "Ficção", 8.7),
    ("Interestelar", 2014, "Ficção", 8.6),
    ("O Poderoso Chefão", 1972, "Drama", 9.2),
    ("Blade Runner", 1982, "Ficção", 8.1),
    ("Plan 9", 1957, "Ficção", 3.9),
]

genero_alvo = "Ficção"
nota_corte = 8.0
aprovados, mais_antigo = filtrar_filmes(catalogo, genero_alvo, nota_corte)

print(f"Filmes aprovados: {aprovados}")
print(f"Filme mais antigo: {mais_antigo[0]} ({mais_antigo[1]})")
