"""
1 - Uma estufa inteligente possui vários sensores. O microcontrolador envia uma lista
de tuplas no formato (id_sensor, temperatura, umidade). As regras de segurança dizem
que a temperatura não pode passar de 35°C e a umidade não pode ficar abaixo de 20%.
Você precisa rastrear simultaneamente o maior valor de uma variável e o menor de
outra, enquanto filtra dados.
Retorno Exigido: Uma lista contendo apenas os id_sensor que dispararam algum
alarme de perigo, e uma tupla (maior_temperatura, menor_umidade) registrada em todo
o período.
Na Main: Crie uma lista simulando pelo menos 4 sensores (certifique-se de forçar pelo
menos um alerta de temperatura e um de umidade). Chame a função passando essa lista.
Imprima no terminal quais sensores entraram em alerta e exiba os picos máximos e
mínimos.
"""


def monitorar_estufa(leituras):
    alertas = []
    maior_temp = leituras[0][1]
    menor_umid = leituras[0][2]

    for id_sensor, temperatura, umidade in leituras:
        if temperatura > maior_temp:
            maior_temp = temperatura
        if umidade < menor_umid:
            menor_umid = umidade

        if temperatura > 35 or umidade < 20:
            if id_sensor not in alertas:
                alertas.append(id_sensor)

    return alertas, (maior_temp, menor_umid)


leituras = [
    (1, 28.5, 55.0),
    (2, 37.2, 45.0),  # alerta de Temperatura
    (3, 30.0, 15.5),  # alerta de umidade
    (4, 25.0, 60.0),
]

alertas, (maior_temp, menor_umid) = monitorar_estufa(leituras)

print(f"Sensores em alerta: {alertas}")
print(f"Maior temperatura registrada: {maior_temp}°C")
print(f"Menor umidade registrada: {menor_umid}%")
