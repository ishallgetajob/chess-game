from board import make_move
from moves import generate_legal_moves
from fen import load_fen, START_FEN
from copy import deepcopy
import time

#implementing perft
def perft(board, state, depth):
    if depth == 0:
        return 1

    moves = generate_legal_moves(
        board, state["turn"], state
    )

    if depth == 1:
        return len(moves)

    total = 0

    for move in moves:
        new_board = deepcopy(board)
        new_state = deepcopy(state)

        make_move(new_board, move, new_state)

        total += perft(
            new_board, new_state, depth - 1
        )

    return total

#implementing perft divide
def perft_divide(board, state, depth):
    if depth < 1:
        raise ValueError("Depth must be at least 1")

    moves = generate_legal_moves(
        board, state["turn"], state
    )

    total = 0

    for move in moves:
        new_board = deepcopy(board)
        new_state = deepcopy(state)

        make_move(new_board, move, new_state)

        count = perft(
            new_board, new_state, depth - 1
        )

        print(move, ":", count)

        total += count

    print("Total nodes:", total)

    return total

#test 1: starting position
def run_tests():
    board, state = load_fen(START_FEN)

    expected = [1, 20, 400, 8902]

    for depth in range(4):
        start = time.monotonic()

        result = perft(board, state, depth)

        elapsed = time.monotonic() - start

        print("Depth:", depth)
        print("Expected:", expected[depth])
        print("Actual:", result)
        print("Time:", round(elapsed, 3), "seconds")

        assert result == expected[depth]

        print("PASSED\n")

#test 2: kiwipete position
    print("Testing Kiwipete position")

    board, state = load_fen(
        "r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/"
        "2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1"
    )

    expected = [1, 48, 2039, 97862]

    for depth in range(1, 3):
        result = perft(board, state, depth)

        print("Depth:", depth)
        print("Expected:", expected[depth])
        print("Actual:", result)

        assert result == expected[depth]

        print("PASSED\n")

#test 3: en passant and endgame
    print("Testing endgame position")

    board, state = load_fen(
        "8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1"
    )

    expected = [1, 14, 191, 2812]

    for depth in range(1, 4):
        result = perft(board, state, depth)

        print("Depth:", depth)
        print("Expected:", expected[depth])
        print("Actual:", result)

        assert result == expected[depth]

        print("PASSED\n")

#test 4: promotion and castling
    print("Testing promotion and castling")

    board, state = load_fen(
        "r3k2r/Pppp1ppp/1b3nbN/nP6/"
        "BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1"
    )

    expected = [1, 6, 264, 9467]

    for depth in range(1, 4):
        result = perft(board, state, depth)

        print("Depth:", depth)
        print("Expected:", expected[depth])
        print("Actual:", result)

        assert result == expected[depth]

        print("PASSED\n")

    print("all perft tests passedddd!!")

if __name__ == "__main__":
    run_tests()
