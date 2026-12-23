# versao (i): 
import random

# lista que faz de tabuleiro de 0 a 8
posicoes = ["0", "1", "2", "3", "4", "5", "6", "7", "8"]

# todas as combinacoes que ganham o jogo
vitorias = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # linhas
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # colunas
    (0, 4, 8), (2, 4, 6),             # diagonais
]

def mostrar():
    # imprime o tabuleiro em 3 linhas
    for linha in range(0, 9, 3):
        print(" | ".join(posicoes[linha:linha + 3]))

def vitoria():
    # ve se alguem fez 3 iguais
    for a, b, c in vitorias:
        if posicoes[a] == posicoes[b] == posicoes[c]:
            return True
    return False

def computador():
    # procura casas que ainda nao tem X nem O
    livres = []
    for i in range(9):
        if posicoes[i] not in "XO":
            livres.append(i)

    # escolhe uma ao calhas
    bot = random.choice(livres)
    print(f"O computador selecionou a posição {bot}")
    return bot

jogador = "X"
for rodada in range(9):
    mostrar()
    if jogador == "X":
        n = int(input(f"{jogador} introduza a posição pretendida: "))
        # obriga a meter numero valido e livre
        while n < 0 or n > 8 or posicoes[n] in "XO":
            n = int(input("Posição ocupada ou inválida (introduza outra posição disponível): "))
    else:
        n = computador()

    posicoes[n] = jogador
    if vitoria():
        mostrar()
        print(f"{jogador} Venceu!")
        break
    # troca de turno entre X e O
    jogador = "O" if jogador == "X" else "X"
else:
    mostrar()
    print("Empate!")
