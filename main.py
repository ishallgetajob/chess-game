from fen import load_fen, START_FEN, generate_fen
from draw import record_position
from moves import generate_legal_moves
import search
import time

#test1: iterative deepening
board, state = load_fen(START_FEN)
record_position(board, state)

start = time.monotonic()

move, score, depth = search.iterative_deepening(
    board, state, 5, 3
)

elapsed = time.monotonic() - start

print("Best move:", move)
print("Score:", score)
print("Completed depth:", depth)
print("Time:", round(elapsed, 2), "seconds")

assert move in generate_legal_moves(board, "w", state)

print("Iterative deepening test passed")

#test 2: very short time limit
board, state = load_fen(START_FEN)
record_position(board, state)

move, score, depth = search.iterative_deepening(
    board, state, 10, 0.01
)

assert move in generate_legal_moves(board, "w", state)

print("Backup move:", move)
print("Completed depth:", depth)

print("Short time limit test passed")

#test 3: find checkmate
board, state = load_fen(
    "7k/8/5KQ1/8/8/8/8/8 w - - 0 1"
)

record_position(board, state)

move, score, depth = search.iterative_deepening(
    board, state, 5, 3
)

assert move == "g6g7"
assert score >= 100000

print("Mating move:", move)
print("Completed depth:", depth)

print("Checkmate test passed")

#test 4: board remains unchanged
board, state = load_fen(START_FEN)
record_position(board, state)

before = generate_fen(board, state)
history_before = state["history"].copy()

search.iterative_deepening(board, state, 5, 1)

assert generate_fen(board, state) == before
assert state["history"] == history_before

assert search.stop_time is None

print("Board and timeout reset test passed")