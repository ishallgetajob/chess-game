from fen import load_fen, START_FEN
from draw import record_position
import search
import time


#test 1: comparing minimax and alpha-beta pruning
board, state = load_fen(START_FEN)
record_position(board, state)

depth = 3

# Normal minimax
search.nodes = 0
start = time.time()

score1 = search.minimax(board, state, depth)

time1 = time.time() - start
nodes1 = search.nodes

# Alpha-beta pruning
search.nodes = 0
start = time.time()

score2 = search.alpha_beta(
    board, state, depth,
    float("-inf"), float("inf")
)

time2 = time.time() - start
nodes2 = search.nodes

print("Minimax score:", score1)
print("Minimax nodes:", nodes1)
print("Minimax time:", round(time1, 3))

print("\nAlpha-beta score:", score2)
print("Alpha-beta nodes:", nodes2)
print("Alpha-beta time:", round(time2, 3))

assert score1 == score2
assert nodes2 <= nodes1

print("\nAlpha-beta comparison trst passed")


#capturing the free QUEEN
board, state = load_fen(
    "4k3/8/8/3q4/8/8/8/3RK3 w - - 0 1"
)

record_position(board, state)

move, score = search.find_best_move(board, state, 2)

print("Best capture:", move)

assert move == "d1d5"

print("Queen capture test passed")


#finding checkmate
board, state = load_fen(
    "7k/8/5KQ1/8/8/8/8/8 w - - 0 1"
)

record_position(board, state)

move, score = search.find_best_move(board, state, 2)

assert move == "g6g7"
assert score >= 100000

print("Checkmate test passed")


#black minimizes correctly
board, state = load_fen(
    "3rk3/8/8/8/3Q4/8/8/4K3 b - - 0 1"
)

record_position(board, state)

move, score = search.find_best_move(board, state, 2)

assert move == "d8d4"

print("Black minimizer test passed")