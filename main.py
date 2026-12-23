from dados import horas, salas


def escolher_sala():
    print("Salas: 1, 2, 3, 4, 5")
    s = int(input("Sala: ")) - 1
    while s < 0 or s > 4:
        s = int(input("Sala invalida (1-5): ")) - 1
    return s


def escolher_hora():
    print("0 - 15h00 | 1 - 18h00 | 2 - 21h00")
    h = int(input("Hora: "))
    while h < 0 or h > 2:
        h = int(input("Hora invalida (0-2): "))
    return horas[h]


def mostrar():
    s = escolher_sala()
    h = escolher_hora()
    grelha = salas[s]["sessoes"][h]
    filas = salas[s]["filas"]

    print("Sala", s + 1, "-", h)
    for i in range(filas):
        print("Fila", i + 1, ":", "|".join(grelha[i]))


def reserva():
    s = escolher_sala()
    h = escolher_hora()
    grelha = salas[s]["sessoes"][h]
    filas = salas[s]["filas"]
    colunas = salas[s]["colunas"]

    n = int(input("Quantos lugares seguidos? "))
    while n < 1 or n > colunas:
        n = int(input("Invalido: "))

    f = int(input("Fila (1-" + str(filas) + "): ")) - 1
    while f < 0 or f >= filas:
        f = int(input("Fila invalida: ")) - 1

    ok = False
    for i in range(colunas - n + 1):
        if grelha[f][i:i + n] == ["."] * n:
            for j in range(i, i + n):
                grelha[f][j] = "X"
            print("Reservado!")
            ok = True
            break

    if ok == False:
        print("Nao ha lugares seguidos livres nessa fila.")


def resumo():
    total_centro = 0.0
    ocupados_centro = 0
    lotacao_centro = 0

    for i in range(5):
        sala = salas[i]
        preco = sala["preco"]
        filas = sala["filas"]
        colunas = sala["colunas"]
        ocup_sala = 0

        for h in horas:
            grelha = sala["sessoes"][h]
            ocup_sessao = 0
            for f in range(filas):
                for c in range(colunas):
                    if grelha[f][c] == "X":
                        ocup_sessao = ocup_sessao + 1

            total_sessao = filas * colunas
            taxa_sessao = (ocup_sessao / total_sessao) * 100
            receita_sessao = ocup_sessao * preco
            print(
                "Sala", i + 1, h,
                "| Ocup:", ocup_sessao, "/", total_sessao,
                "| Taxa:", round(taxa_sessao, 1), "%",
                "| Euros:", round(receita_sessao, 2),
            )
            ocup_sala = ocup_sala + ocup_sessao

        receita_sala = ocup_sala * preco
        print("Total Sala", i + 1, ":", round(receita_sala, 2), "EUR")

        ocupados_centro = ocupados_centro + ocup_sala
        lotacao_centro = lotacao_centro + (filas * colunas * 3)
        total_centro = total_centro + receita_sala

    taxa_centro = (ocupados_centro / lotacao_centro) * 100
    print("CENTRO COMERCIAL -> Ocup:", ocupados_centro, "/", lotacao_centro,
          "| Taxa:", round(taxa_centro, 1), "%",
          "| Total EUR:", round(total_centro, 2))


op = 0
while op != 4:
    print("\n1 - Mostrar sala/hora")
    print("2 - Reservar")
    print("3 - Ocupacao e receitas")
    print("4 - Sair")
    op = int(input("Opcao: "))

    if op == 1:
        mostrar()
    elif op == 2:
        reserva()
    elif op == 3:
        resumo()
    elif op == 4:
        resumo()
    else:
        print("Opcao invalida")