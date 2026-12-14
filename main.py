from fen import load_fen, START_FEN
from evaluation import (
    evaluate_board,
    evaluate_material,
    evaluate_position,
    evaluate_pawn_structure,
    evaluate_mobility,
    is_endgame
)

board, state = load_fen(START_FEN)

print("Material:", evaluate_material(board))
print("Position:", evaluate_position(board))
print("Pawn structure:", evaluate_pawn_structure(board))
print("Mobility:", evaluate_mobility(board))
print("Total:", evaluate_board(board))

assert evaluate_board(board) == 0

print("Starting position test passed!")


#central knight vs corner knight testing
board, state = load_fen(
    "4k3/8/8/8/8/8/8/N3K3 w - - 0 1"
)

corner_score = evaluate_board(board)

board, state = load_fen(
    "4k3/8/8/8/3N4/8/8/4K3 w - - 0 1"
)

center_score = evaluate_board(board)

print("Corner knight:", corner_score)
print("Center knight:", center_score)

assert center_score > corner_score

print("Knight position test passed!")


#pawn structure testing
board, state = load_fen(
    "4k3/8/8/8/8/8/3PP3/4K3 w - - 0 1"
)

good_structure = evaluate_pawn_structure(board)

board, state = load_fen(
    "4k3/8/8/8/8/3P4/3P4/4K3 w - - 0 1"
)

bad_structure = evaluate_pawn_structure(board)

print("Good pawn structure:", good_structure)
print("Bad pawn structure:", bad_structure)

assert good_structure > bad_structure

print("Pawn structure test passed!")


# endgame detection
board, state = load_fen(START_FEN)

assert not is_endgame(board)

board, state = load_fen(
    "4k3/8/8/8/8/8/4P3/4K3 w - - 0 1"
)

assert is_endgame(board)

print("Endgame detection test passed!")


# opening move evaluation
from board import make_move

board, state = load_fen(START_FEN)

before = evaluate_board(board)

make_move(board, "e2e4", state)

after = evaluate_board(board)

print("Before e2e4:", before)
print("After e2e4:", after)

assert after > before

print("Opening move evaluation test passed!")