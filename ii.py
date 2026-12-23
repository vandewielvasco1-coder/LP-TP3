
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

def computador(simbolo):
    livres = []
    for i in range(9):
        if posicoes[i] not in "XO":
            livres.append(i)

    bot = random.choice(livres)
    print(f"O computador ({simbolo}) selecionou a posição {bot}")
    return bot

jogador = "X"
for rodada in range(9):
    mostrar()
    n = computador(jogador)

    posicoes[n] = jogador
    if vitoria():
        mostrar()
        print(f"{jogador} Venceu!")
        break
    jogador = "O" if jogador == "X" else "X"
else:
    mostrar()
    print("Empate!")
