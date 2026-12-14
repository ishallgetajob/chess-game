from board import create_board, print_board, make_move
from moves import generate_legal_moves
from state import create_state

board = create_board()
state = create_state()

make_move(board, "e2e4", state)
make_move(board, "a7a6", state)
make_move(board, "e4e5", state)
make_move(board, "d7d5", state)

print("Before en passant:")
print_board(board)

print("En passant target:", state["en_passant"])

moves = generate_legal_moves(board, "w", state)

print("Legal moves:", moves)

assert "e5d6" in moves

make_move(board, "e5d6", state)

print("\nAfter en passant:")
print_board(board)

print("En passant target:", state["en_passant"])

assert board[2][3] == "wP"
assert board[3][3] == "--"
assert board[3][4] == "--"
assert state["en_passant"] is None

print("En passant test passed!")