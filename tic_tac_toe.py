
def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board, player):

    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False


def tic_tac_toe():

    board = [[" " for _ in range(3)] for _ in range(3)]

    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")

    for turn in range(9):

        print_board(board)

        print("Player", current_player, "turn")

        try:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter column (0-2): "))

            if row not in range(3) or col not in range(3):
                print("Invalid position! Try again.")
                continue

            if board[row][col] != " ":
                print("Cell already occupied! Try again.")
                continue

        except ValueError:
            print("Please enter valid numbers!")
            continue

        board[row][col] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print("Player", current_player, "wins!")
            return

        current_player = "O" if current_player == "X" else "X"

    print_board(board)
    print("Game Draw!")


tic_tac_toe()

