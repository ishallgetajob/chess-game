def create_board(): #def is used to define a function in Python.
    board = [
        ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
        ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"],
        ["--", "--", "--", "--", "--", "--", "--", "--"],
        ["--", "--", "--", "--", "--", "--", "--", "--"],
        ["--", "--", "--", "--", "--", "--", "--", "--"],
        ["--", "--", "--", "--", "--", "--", "--", "--"],
        ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"],
        ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"]
    ]

    return board #Returns the chessboard to wherever the function was called.


def print_board(board): #function that receives the chessboard as a parameter and displays it
    for row in range(8):
        print(8 - row, end="  ")

        for col in range(8):
            print(board[row][col], end=" ")

        print()

    print("   a  b  c  d  e  f  g  h")