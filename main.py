from fen import load_fen, START_FEN
from board import print_board
from search import find_best_move, minimax
from draw import record_position, play_move
from moves import generate_legal_moves

#test 1: Engine chooses an opening move
board, state = load_fen(START_FEN)
record_position(board, state)

move, score = find_best_move(board, state, 2)

print("Best move:", move)
print("Evaluation:", score)

assert move in generate_legal_moves(board, "w", state)

play_move(board, move, state)
print_board(board)

print("Opening move test passed!")


#test 2: capturing a free queen
board, state = load_fen(
    "4k3/8/8/3q4/8/8/8/3RK3 w - - 0 1"
)

record_position(board, state)

move, score = find_best_move(board, state, 2)

print("Best capture:", move)
print("Score:", score)

assert move == "d1d5"

print("Queen capture test passed!")

#test 3: finding checkmate in one move
board, state = load_fen(
    "7k/8/5KQ1/8/8/8/8/8 w - - 0 1"
)

record_position(board, state)

move, score = find_best_move(board, state, 2)

print("Mating move:", move)
print("Score:", score)

assert move == "g6g7"
assert score >= 100000

print("Checkmate test passed!")

#test 4: black chooses the best move
board, state = load_fen(
    "3rk3/8/8/8/3Q4/8/8/4K3 b - - 0 1"
)

record_position(board, state)

move, score = find_best_move(board, state, 2)

print("Black's best move:", move)

assert move == "d8d4"

print("Black minimizer test passed!")

#test 5: original board remains unchanged
from fen import generate_fen

board, state = load_fen(START_FEN)
record_position(board, state)

before = generate_fen(board, state)
history_before = state["history"].copy()

find_best_move(board, state, 2)

after = generate_fen(board, state)

assert before == after
assert state["history"] == history_before

print("Board and state copy test passed!")