def Introduction():
    print(f"Welcome to Tic Tac Toe")
    print("=" * 44)
    print(f"GAME RULES:")
    print(
        "Each player can place one mark (or stone)\n"
        "per turn on the 3x3 grid. The WINNER is\n"
        "who succeeds in placing three of their\n"
        "marks in a:\n"
        "* horizontal,\n"
        "* vertical or\n"
        "* diagonal row"
    )
    print("=" * 44)
    print("Let's start the game")


def Who_plays(round):
    if round % 2 != 0:
        symbol = "o"
    else:
        symbol = "x"

    return symbol

def Make_move(move_number, game_board, symbol):
    index_map = {
        1: (0, 0), 2: (0, 1), 3: (0, 2),
        4: (1, 0), 5: (1, 1), 6: (1, 2),
        7: (2, 0), 8: (2, 1), 9: (2, 2)
    }
    row, col = index_map[move_number]
    game_board[row][col] = symbol

def Draw_board(board):
    print("+---+---+---+")
    for row in board:
        print("| " + " | ".join(row) + " |")
        print("+---+---+---+")

def Check_board(game_board, symbol):
    for i in range(3):
        if all(game_board[i][j] == symbol for j in range(3)) or all(game_board[j][i] == symbol for j in range(3)):
            return True
        
    if all(game_board[i][i] == symbol for i in range(3)) or all(game_board[i][2 - i] == symbol for i in range(3)):
        return True
    
    return False

def Main():
    print("-" * 44)
    game_board = [[" " for _ in range(3)] for _ in range(3)]
    Draw_board(game_board)

    game_list = list(range(1, 10))
    round = 0

    while game_list:

        symbol = Who_plays(round + 1)
        print("=" * 44)

        move_number = input(f"Player {symbol} | Please enter your move number: ")
        print("=" * 44)

        if not move_number.isdigit():
            print("You didn't enter a number, try again.")
            continue

        move_number_int = int(move_number)

        if move_number_int not in range(1, 10):
            print("You didn't enter a number in interval <1-9>, try again.")
            continue

        if move_number_int not in game_list:
            print("You didn't choose an empty cell, try again.")
            continue

        round += 1
        game_list.remove(move_number_int)
        Make_move(move_number_int, game_board, symbol)
        Draw_board(game_board)

        if Check_board(game_board, symbol):
            print("=" * 44)
            print(f"Congratulations, the player {symbol} WON!")
            print("=" * 44)
            break
        
    else:
        print("=" * 44)
        print("Nobody won, the game ended in a draw.")
        print("=" * 44)


if __name__ == "__main__":
    Introduction()
    Main()