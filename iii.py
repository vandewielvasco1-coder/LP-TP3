# versao (iii)
import random

posicoes = ["0", "1", "2", "3", "4", "5", "6", "7", "8"]

vitorias = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

def mostrar():
    for linha in range(0, 9, 3):
        print(" | ".join(posicoes[linha:linha + 3]))

def vitoria():
    for a, b, c in vitorias:
        if posicoes[a] == posicoes[b] == posicoes[c]:
            return True
    return False

def jogada_decisiva(simbolo):
    # ve se ha alguma linha com 2 simbolos iguais e 1 casa livre para ganhar ou bloquear
    for a, b, c in vitorias:
        linha = [posicoes[a], posicoes[b], posicoes[c]]
        if linha.count(simbolo) == 2:
            for i in (a, b, c):
                if posicoes[i] not in "XO":
                    return i
    return None

def computador():
    livres = [i for i in range(9) if posicoes[i] not in "XO"]

    # 1. tenta ganhar se der
    jogada = jogada_decisiva("O")
    if jogada is not None:
        print(f"O computador selecionou a posição {jogada} (para ganhar)")
        return jogada

    # 2. tenta bloquear o X
    jogada = jogada_decisiva("X")
    if jogada is not None:
        print(f"O computador selecionou a posição {jogada} (para bloquear)")
        return jogada

    # 3. se o meio estiver livre, fica com ele
    if 4 in livres:
        print("O computador selecionou a posição 4")
        return 4

    # 4. tenta um canto
    cantos = [c for c in (0, 2, 6, 8) if c in livres]
    if cantos:
        bot = random.choice(cantos)
        print(f"O computador selecionou a posição {bot}")
        return bot

    # 5. o que sobrar
    bot = random.choice(livres)
    print(f"O computador selecionou a posição {bot}")
    return bot

jogador = "X"
for rodada in range(9):
    mostrar()
    if jogador == "X":
        n = int(input(f"{jogador} introduza a posição pretendida: "))
        while n < 0 or n > 8 or posicoes[n] in "XO":
            n = int(input("Posição ocupada ou inválida (introduza outra posição disponível): "))
    else:
        n = computador()

    posicoes[n] = jogador
    if vitoria():
        mostrar()
        print(f"{jogador} Venceu!")
        break
    jogador = "O" if jogador == "X" else "X"
else:
    mostrar()
    print("Empate!")
