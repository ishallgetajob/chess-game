from board import make_move, get_coordinates
from evaluation import evaluate_board, PIECE_VALUES
from moves import generate_legal_moves, is_in_check
from draw import draw_reason, play_move
from copy import deepcopy

MATE_SCORE = 100000
nodes = 0

#implementing minimax
def minimax(board, state, depth):
    global nodes
    nodes += 1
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
    global nodes
    nodes = 0

    if depth < 1:
        raise ValueError("Depth must be at least 1")

    color = state["turn"]
    moves = generate_legal_moves(board, color, state)

    if len(moves) == 0:
        return None, alpha_beta(
            board, state, depth,
            float("-inf"), float("inf")
        )

    moves = order_moves(board, moves, state)

    best_move = None
    alpha = float("-inf")
    beta = float("inf")

    if color == "w":
        best_score = float("-inf")
    else:
        best_score = float("inf")

    for move in moves:
        new_board = deepcopy(board)
        new_state = deepcopy(state)

        play_move(new_board, move, new_state)

        score = alpha_beta(
            new_board, new_state,
            depth - 1, alpha, beta
        )

        if color == "w":
            if score > best_score:
                best_score = score
                best_move = move

            alpha = max(alpha, best_score)

        else:
            if score < best_score:
                best_score = score
                best_move = move

            beta = min(beta, best_score)

    return best_move, best_score


#alpha-beta pruning
def alpha_beta(board, state, depth, alpha, beta):
    global nodes
    nodes += 1

    color = state["turn"]
    moves = generate_legal_moves(board, color, state)

    #checkmate or stalemate
    if len(moves) == 0:
        if is_in_check(board, color):
            if color == "w":
                return -MATE_SCORE - depth
            else:
                return MATE_SCORE + depth

        return 0

    #draw
    if draw_reason(board, state) is not None:
        return 0

    if depth == 0:
        return evaluate_board(board)

    moves = order_moves(board, moves, state)

    #white maximizes
    if color == "w":
        best_score = float("-inf")

        for move in moves:
            new_board = deepcopy(board)
            new_state = deepcopy(state)

            play_move(new_board, move, new_state)

            score = alpha_beta(
                new_board, new_state,
                depth - 1, alpha, beta
            )

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            if alpha >= beta:
                break

        return best_score

    #black minimizes
    else:
        best_score = float("inf")

        for move in moves:
            new_board = deepcopy(board)
            new_state = deepcopy(state)

            play_move(new_board, move, new_state)

            score = alpha_beta(
                new_board, new_state,
                depth - 1, alpha, beta
            )

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if alpha >= beta:
                break

        return best_score


#move scoring func
def score_move(board, move, state):
    score = 0

    start_row, start_col = get_coordinates(move[:2])
    end_row, end_col = get_coordinates(move[2:4])

    attacker = board[start_row][start_col]
    victim = board[end_row][end_col]

    # Normal capture
    if victim != "--":
        score += 10 * PIECE_VALUES[victim[1]]
        score -= PIECE_VALUES[attacker[1]]

    # En passant capture
    elif attacker[1] == "P":
        if move[2:4] == state["en_passant"]:
            if start_col != end_col:
                score += 900

    # Pawn promotion
    if len(move) == 5:
        promoted_piece = move[4].upper()
        score += 10000 + PIECE_VALUES[promoted_piece]

    # Castling
    if attacker[1] == "K":
        if abs(end_col - start_col) == 2:
            score += 50

    return score

#sorting the moves
def order_moves(board, moves, state):
    ordered_moves = sorted(
        moves,
        key=lambda move: score_move(board, move, state),
        reverse=True
    )

    return ordered_moves
    