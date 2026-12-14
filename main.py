from board import print_board, make_move
from moves import generate_legal_moves
from fen import load_fen, generate_fen, START_FEN

board, state = load_fen(START_FEN)

print_board(board)

print("Turn:", state["turn"])
print("Castling:", state["castling"])
print("En passant:", state["en_passant"])
print("Halfmove:", state["halfmove"])
print("Fullmove:", state["fullmove"])

print("Legal moves:", len(generate_legal_moves(
    board, state["turn"], state
)))

print("Generated FEN:", generate_fen(board, state))

assert generate_fen(board, state) == START_FEN

print("Starting FEN test passed ^^")



make_move(board, "e2e4", state)

print("\nFEN after e2e4:")
print(generate_fen(board, state))

assert state["turn"] == "b"
assert state["en_passant"] == "e3"
assert state["halfmove"] == 0
assert state["fullmove"] == 1

assert generate_fen(board, state) == "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1"

print("Move FEN test passed xd")



fen = "k7/4P3/8/8/8/8/8/4K3 w - - 0 1"

board, state = load_fen(fen)

print("\nCustom position:")
print_board(board)

moves = generate_legal_moves(board, state["turn"], state)

print("Legal moves:", moves)

assert "e7e8q" in moves
assert "e7e8r" in moves
assert "e7e8b" in moves
assert "e7e8n" in moves

assert generate_fen(board, state) == fen

print("Custom FEN test passed ^^")



board, state = load_fen(START_FEN)

make_move(board, "e2e4", state)
make_move(board, "e7e5", state)
make_move(board, "g1f3", state)
make_move(board, "b8c6", state)

assert state["turn"] == "w"
assert state["halfmove"] == 2
assert state["fullmove"] == 3

make_move(board, "d2d4", state)

assert state["halfmove"] == 0

make_move(board, "e5d4", state)

assert state["halfmove"] == 0
assert state["fullmove"] == 4
assert state["turn"] == "w"

print("Move counter test passed xdd")