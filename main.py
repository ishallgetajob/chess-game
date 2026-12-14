from board import create_board, print_board, make_move
from moves import generate_legal_moves, game_status

board = create_board() #chessboard store garyo

print("Starting moves:", len(generate_legal_moves(board, "w")))

make_move(board, "f2f3")
make_move(board, "e7e5")
make_move(board, "g2g4")
make_move(board, "d8h4")

print_board(board) #displays the board

print("Status:", game_status(board, "w"))
print("Legal moves:", generate_legal_moves(board, "w"))