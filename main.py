from board import print_board, make_move
from moves import generate_legal_moves
from state import create_state

board = []

for row in range(8):
    board.append(["--"] * 8)

board[7][4] = "wK"
board[7][0] = "wR"
board[7][7] = "wR"
board[0][4] = "bK"

state = create_state()

print("Before castling:")
print_board(board)

print("Legal moves:", generate_legal_moves(board, "w", state))

#assert check whether a condition is true or not
assert "e1g1" in generate_legal_moves(board, "w", state)
assert "e1c1" in generate_legal_moves(board, "w", state)

make_move(board, "e1g1", state)

print("\nAfter castling:")
print_board(board)

print("Castling rights:", state["castling"])