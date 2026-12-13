


def print_solution(board, n):
    for i in range(n):
        for j in range(n):
            if board[i][j] == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
    print()


def is_safe(board, row, col, n):

    # Check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal
    i = row
    j = col

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i = row
    j = col

    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve_n_queen(board, row, n):

    # Base condition: All queens placed
    if row == n:
        print_solution(board, n)
        return 1

    count = 0

    # Try each column
    for col in range(n):

        if is_safe(board, row, col, n):

            # Place queen
            board[row][col] = 1

            # Recursive call
            count += solve_n_queen(board, row + 1, n)

            # Backtracking
            board[row][col] = 0

    return count


# Main program
n = int(input("Enter number of queens: "))

if n <= 0:
    print("Please enter a positive number.")

else:
    board = [[0 for j in range(n)] for i in range(n)]

    total = solve_n_queen(board, 0, n)

    if total == 0:
        print("No solution exists")
    else:
        print("Total number of solutions:", total)

