horas = ["15h00", "18h00", "21h00"]

# Configuracao simples de cada sala: [filas, colunas, preco]
config_salas = [
    [5, 6, 6.0],    # Sala 1
    [6, 8, 7.0],    # Sala 2
    [4, 5, 5.5],    # Sala 3
    [7, 7, 8.0],    # Sala 4
    [5, 10, 7.5],   # Sala 5
]

salas = []

for cfg in config_salas:
    filas = cfg[0]
    colunas = cfg[1]
    preco = cfg[2]

    sessoes = {}
    for h in horas:
        grelha = []
        for f in range(filas):
            grelha.append(["."] * colunas)
        sessoes[h] = grelha

    sala_info = {
        "filas": filas,
        "colunas": colunas,
        "preco": preco,
        "sessoes": sessoes,
    }
    salas.append(sala_info)