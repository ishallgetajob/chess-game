from fen import load_fen, START_FEN
from board import make_move
from evaluation import evaluate_material, evaluate_board

# Test 1: Starting position
board, state = load_fen(START_FEN)

score = evaluate_board(board)

print("Starting position:", score)

assert score == 0

#test 2 : white has extraw queen
board, state = load_fen(
    "4k3/8/8/8/8/8/8/3QK3 w - - 0 1"
)

score = evaluate_board(board)

print("White queen advantage:", score)

assert score == 900

#test 3: black has extra rook
board, state = load_fen(
    "r3k3/8/8/8/8/8/8/4K3 w - - 0 1"
)

score = evaluate_board(board)

print("Black rook advantage:", score)

assert score == -500

#test 4: white captures a pawn
board, state = load_fen(START_FEN)

make_move(board, "e2e4", state)
make_move(board, "d7d5", state)
make_move(board, "e4d5", state)

score = evaluate_board(board)

print("After white captures pawn:", score)

assert score == 100

#test 5: promotion changes material value
board, state = load_fen(
    "k7/4P3/8/8/8/8/8/4K3 w - - 0 1"
)

assert evaluate_board(board) == 100

make_move(board, "e7e8q", state)

score = evaluate_board(board)

print("After promotion:", score)

assert score == 900

print("all material evaluation tests passed")