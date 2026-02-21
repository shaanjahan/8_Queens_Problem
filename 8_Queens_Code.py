"""
Eight Queens Problem - Backtracking Solution
============================================
This places 8 queens on an 8x8 chessboard so that no two queens
attack each other. There will be no shared row, column, or diagonal.
By: Lamae A. Maharaj
"""


def is_safe(board, row, col):
    """
    Check if placing a queen at (row, col) is safe.
    There is only a need to check columns to the LEFT since we
    fill the board left to right, one column at a time.
    """
    # Check same row (to the left)
    for j in range(col):
        if board[j] == row:
            return False

    # Check upper-left diagonal
    r, c = row - 1, col - 1
    while r >= 0 and c >= 0:
        if board[c] == r:
            return False
        r -= 1
        c -= 1

    # Check lower-left diagonal
    r, c = row + 1, col - 1
    while r < 8 and c >= 0:
        if board[c] == r:
            return False
        r += 1
        c -= 1

    return True


def solve(board, col, solutions):
    """
    Recursively place queens column by column using backtracking.
    """
    # Base case: all 8 queens placed successfully
    if col == 8:
        solutions.append(board[:])  # save a copy of this solution
        return

    # Try placing a queen in each row of the current column
    for row in range(8):
        if is_safe(board, row, col):
            board[col] = row          # place queen
            solve(board, col + 1, solutions)  # recurse to next column
            board[col] = -1           # backtrack (remove queen)


def print_board(solution):
    """Printing chessboard here:"""
    print("  " + " ".join(str(c) for c in range(8)))
    for row in range(8):
        line = f"{row} "
        for col in range(8):
            if solution[col] == row:
                line += "Q "
            else:
                # Checkerboard pattern for readability
                line += ". "
        print(line)


def main():
    board = [-1] * 8   # board[c] = row of queen in column c (-1 = empty)
    solutions = []

    solve(board, 0, solutions)

    print(f"Number of solutions found: {len(solutions)}\n")

    # Print the first 3 solutions as boards
    for i, solution in enumerate(solutions[:]):
        print(f"--- Solution {i + 1}: {solution} ---")
        print_board(solution)
        print()


if __name__ == "__main__":
    main()