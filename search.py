from board import make_move
from moves import generate_legal_moves, is_in_check
from evaluation import evaluate_board
from draw import draw_reason, play_move
from copy import deepcopy

MATE_SCORE = 100000

#implementing minimax
def minimax(board, state, depth):
    color = state["turn"]
    moves = generate_legal_moves(board, color, state)

    # Checkmate or stalemate
    if len(moves) == 0:
        if is_in_check(board, color):
            if color == "w":
                return -MATE_SCORE - depth
            else:
                return MATE_SCORE + depth

        return 0

    # Draw
    if draw_reason(board, state) is not None:
        return 0

    # Stop searching at the required depth
    if depth == 0:
        return evaluate_board(board)

    # White tries to maximize the score
    if color == "w":
        best_score = float("-inf")

        for move in moves:
            new_board = deepcopy(board)
            new_state = deepcopy(state)

            play_move(new_board, move, new_state)

            score = minimax(new_board, new_state, depth - 1)

            if score > best_score:
                best_score = score

        return best_score

    # Black tries to minimize the score
    else:
        best_score = float("inf")

        for move in moves:
            new_board = deepcopy(board)
            new_state = deepcopy(state)

            play_move(new_board, move, new_state)

            score = minimax(new_board, new_state, depth - 1)

            if score < best_score:
                best_score = score

        return best_score

#best move selection
def find_best_move(board, state, depth):
    color = state["turn"]
    moves = generate_legal_moves(board, color, state)

    best_move = None

    if color == "w":
        best_score = float("-inf")
    else:
        best_score = float("inf")

    for move in moves:
        new_board = deepcopy(board)
        new_state = deepcopy(state)

        play_move(new_board, move, new_state)

        score = minimax(new_board, new_state, depth - 1)

        if color == "w":
            if score > best_score:
                best_score = score
                best_move = move

        else:
            if score < best_score:
                best_score = score
                best_move = move

    return best_move, best_score