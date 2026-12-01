"""
8 - Apuração de Urna Eletrônica: Recebemos uma lista gigantesca embaralhada
contendo os IDs dos candidatos que receberam votos. O voto em branco é o ID 0. O
sistema não sabe previamente quais são os IDs válidos.
Retorno exigido: Uma estrutura em formato de lista de listas (ex: [[id,
total_votos], ...]) resumindo a eleição, o ID do candidato vencedor e a
porcentagem de votos em branco.
"""


def apuracao_urna(votos):
    contagem = {}

    for id_voto in votos:
        if id_voto in contagem:
            contagem[id_voto] += 1

    resumo = []
    for id_voto in contagem:
        resumo.append([id_voto, contagem[id_voto]])

    vencedor = None
    maior = 0
    for id_voto in contagem:
        if id_voto != 0 and contagem[id_voto] > maior:
            maior = contagem[id_voto]
            vencedor = id_voto

    if len(votos) == 0:
        pct_branco = 0.0
    else:
        pct_branco = contagem.get(0, 0) / len(votos) * 100

    return resumo, vencedor, pct_branco


votos = [3, 6, 6, 6, 9, 9, 6, 4, 0, 2, 2, 1]
resumo, vencedor, pct_branco = apuracao_urna(votos)

print(f"Resumo: {resumo}")
print(f"Vencedor: {vencedor}")
print(f"Votos em branco: {pct_branco:.2f}%")
