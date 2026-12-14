from fen import load_fen, START_FEN, generate_fen
from draw import record_position
from evaluation import evaluate_board
from moves import generate_legal_moves
import search

#test 1: identify tactical moves
board, state = load_fen(START_FEN)

assert not search.is_tactical_move(
    board, "e2e4", state
)

board, state = load_fen(
    "4k3/8/8/3q4/8/8/8/3RK3 w - - 0 1"
)

assert search.is_tactical_move(
    board, "d1d5", state
)

print("Tactical move test passed")

#test 2: detect a free queen
board, state = load_fen(
    "4k3/8/8/3q4/8/8/8/3RK3 w - - 0 1"
)

record_position(board, state)

normal_score = evaluate_board(board)

q_score = search.quiescence(
    board, state,
    float("-inf"), float("inf")
)

print("Normal evaluation:", normal_score)
print("Quiescence evaluation:", q_score)

assert q_score > normal_score

print("Quiescence capture test passed")

#test3: Avoid a bad capture
board, state = load_fen(
    "4k3/8/2p5/3p4/8/8/8/3QK3 w - - 0 1"
)

record_position(board, state)

move, score = search.find_best_move(board, state, 1)

print("Best move:", move)
print("Score:", score)

assert move != "d1d5"

print("Bad capture avoidance test passed:d")

#checkmate detection
board, state = load_fen(
    "7k/8/5KQ1/8/8/8/8/8 w - - 0 1"
)

record_position(board, state)

move, score = search.find_best_move(board, state, 1)

assert move == "g6g7"
assert score >= 100000

print("Checkmate test passed!")

#test 5: Verify board remains unchanged
board, state = load_fen(START_FEN)
record_position(board, state)

before = generate_fen(board, state)
history_before = state["history"].copy()

search.find_best_move(board, state, 2)

assert generate_fen(board, state) == before
assert state["history"] == history_before

print("Board and state test passed oo")