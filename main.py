from fen import load_fen, START_FEN
from moves import generate_legal_moves
from draw import record_position
import search
import time

#test 1: capture prioritu
board, state = load_fen(
    "4k3/8/8/3q4/8/8/8/3RK3 w - - 0 1"
)

moves = generate_legal_moves(board, "w", state)

ordered = search.order_moves(board, moves, state)

print("Original moves:", moves)
print("Ordered moves:", ordered)

assert ordered[0] == "d1d5"

print("Capture ordering test passed!")


#test 2: promotion priority
board, state = load_fen(
    "k7/4P3/8/8/8/8/8/4K3 w - - 0 1"
)

moves = generate_legal_moves(board, "w", state)

ordered = search.order_moves(board, moves, state)

print("Ordered promotion moves:", ordered)

assert ordered[0] == "e7e8q"

print("Promotion ordering test passed!!")

#en passant priority
board, state = load_fen(
    "4k3/8/8/3pP3/8/8/8/4K3 w - d6 0 1"
)

moves = generate_legal_moves(board, "w", state)

ordered = search.order_moves(board, moves, state)

assert ordered[0] == "e5d6"

print("En passant ordering test passed!")

#test 4: compare performance
board, state = load_fen(START_FEN)
record_position(board, state)

depth = 3

search.nodes = 0
start = time.time()

score1 = search.minimax(board, state, depth)

nodes1 = search.nodes
time1 = time.time() - start

search.nodes = 0
start = time.time()

score2 = search.alpha_beta(
    board, state, depth,
    float("-inf"), float("inf")
)

nodes2 = search.nodes
time2 = time.time() - start

print("\nMinimax score:", score1)
print("Minimax nodes:", nodes1)
print("Minimax time:", round(time1, 3))

print("\nOrdered alpha-beta score:", score2)
print("Ordered alpha-beta nodes:", nodes2)
print("Ordered alpha-beta time:", round(time2, 3))

assert score1 == score2
assert nodes2 <= nodes1

reduction = (1 - nodes2 / nodes1) * 100

print("Node reduction:", round(reduction, 2), "%")

print("Search comparison test passed!!!")

#verify next move selection
board, state = load_fen(
    "4k3/8/8/3q4/8/8/8/3RK3 w - - 0 1"
)

record_position(board, state)

move, score = search.find_best_move(board, state, 2)

print("Best move:", move)
print("Score:", score)

assert move == "d1d5"

print("Best move test passed!!")
