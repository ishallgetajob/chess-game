from board import print_board, make_move
from moves import generate_legal_moves

board = []

for row in range(8):
    board.append(["--"] * 8) #multiply the list by 8 repeats the elements 8 times

board[7][4] = "wK"
board[0][0] = "bK"
board[1][4] = "wP"

print("Before promotion:")
print_board(board)

print("Legal moves:", generate_legal_moves(board, "w"))

make_move(board, "e7e8n")

print("\nAfter promotion:")
print_board(board)