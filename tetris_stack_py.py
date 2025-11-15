"""
Pequeno projeto: Tetris Stack Challenge
Descrição: Empilhar blocos que caem verticalmente, validando colisões e altura final.
"""
import random
import time

WIDTH = 8
HEIGHT = 12

# Representação da área
board = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]

# Bloco simples 1x1
def new_block():
    return {"x": random.randint(0, WIDTH-1), "y": 0}

def print_board(board):
    print("\n" + "=" * (WIDTH + 2))
    for row in board:
        print("|" + "".join(row) + "|")
    print("=" * (WIDTH + 2))


def can_move(block):
    if block["y"] + 1 >= HEIGHT:
        return False
    if board[block["y"] + 1][block["x"]] == "#":
        return False
    return True


def place_block(block):
    board[block["y"]][block["x"]] = "#"


def game_loop():
    score = 0
    for _ in range(20):  # 20 blocos
        block = new_block()

        while can_move(block):
            block["y"] += 1
            time.sleep(0.05)

        place_block(block)
        score += 1
        print_board(board)
        print(f"Score: {score}")

    print("Jogo finalizado! Pontuação:", score)


if __name__ == "__main__":
    print("Iniciando Tetris Stack Challenge...")
    game_loop()
