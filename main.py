from board import create_board, print_board, make_move #board bata tyo banako duita functions import garyo
import moves

board = create_board() #chessboard store garyo


make_move(board, "e2e4")
make_move(board, "e7e5") #displays the board

print_board(board)

print("White moves:", len(moves.generate_moves(board, "w")))
print("Black moves:", len(moves.generate_moves(board, "b")))