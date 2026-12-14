from fen import load_fen, START_FEN
from draw import (
    insufficient_material,
    fifty_move_rule,
    threefold_repetition,
    record_position,
    play_move,
    get_game_result
)
#insufficiet material
# King vs king
board, state = load_fen(
    "4k3/8/8/8/8/8/8/4K3 w - - 0 1"
)

assert insufficient_material(board)

# King and knight vs king
board, state = load_fen(
    "4k3/8/8/8/8/8/8/4K1N1 w - - 0 1"
)

assert insufficient_material(board)

# King and rook vs king
board, state = load_fen(
    "4k3/8/8/8/8/8/8/4K2R w - - 0 1"
)

assert not insufficient_material(board)

print("Insufficient material tests passed")


#50 move rule
board, state = load_fen(
    "4k3/8/8/8/8/8/8/R3K3 w - - 99 50"
)

assert not fifty_move_rule(state)

play_move(board, "a1a2", state)

assert state["halfmove"] == 100
assert fifty_move_rule(state)

print("Fifty-move rule test passed! xd")


#threefold repetition
board, state = load_fen(START_FEN)

record_position(board, state)

for i in range(2):
    play_move(board, "g1f3", state)
    play_move(board, "g8f6", state)
    play_move(board, "f3g1", state)
    play_move(board, "f6g8", state)

assert threefold_repetition(board, state)

print("Threefold repetition test passed!")
print("Game result:", get_game_result(board, state))

#checkmate priority
board, state = load_fen(
    "7k/6Q1/6K1/8/8/8/8/8 b - - 100 51"
)

assert get_game_result(board, state) == "checkmate"

print("Checkmate priority test passed :d")