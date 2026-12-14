import time
from threading import Event
from board import make_move, get_coordinates
from evaluation import evaluate_board, PIECE_VALUES
from moves import generate_legal_moves, is_in_check
from draw import draw_reason, play_move
from copy import deepcopy

MATE_SCORE = 100000
nodes = 0
MAX_Q_DEPTH = 4
stop_time = None
stop_event = Event()

class SearchTimeout(Exception):
    pass #leaves the class body empty

def check_time():
    if stop_event.is_set():
        raise SearchTimeout()

    if stop_time is not None:
        if time.monotonic() >= stop_time:
            raise SearchTimeout()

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
        check_time()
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
    check_time()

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
        return quiescence(board, state, alpha, beta)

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

#tactical moves
def is_tactical_move(board, move, state):
    start_row, start_col = get_coordinates(move[:2])
    end_row, end_col = get_coordinates(move[2:4])

    piece = board[start_row][start_col]
    target = board[end_row][end_col]

    # Normal capture
    if target != "--":
        return True

    # Pawn promotion
    if len(move) == 5:
        return True

    # En passant
    if piece[1] == "P":
        if move[2:4] == state["en_passant"]:
            if start_col != end_col:
                return True

    return False

def quiescence(board, state, alpha, beta, q_depth=0):
    global nodes
    nodes += 1
    check_time()

    color = state["turn"]
    moves = generate_legal_moves(board, color, state)
    in_check = is_in_check(board, color)

    # Checkmate or stalemate
    if len(moves) == 0:
        if in_check:
            if color == "w":
                return -MATE_SCORE + q_depth
            else:
                return MATE_SCORE - q_depth

        return 0

    # Draw
    if draw_reason(board, state) is not None:
        return 0

    stand_pat = evaluate_board(board)

    # Limit extra search depth
    if q_depth >= MAX_Q_DEPTH:
        return stand_pat

    # Only search tactical moves unless in check
    if not in_check:
        tactical_moves = []

        for move in moves:
            if is_tactical_move(board, move, state):
                tactical_moves.append(move)

        moves = tactical_moves

    moves = order_moves(board, moves, state)

    # White maximizes
    if color == "w":
        if in_check:
            best_score = float("-inf")
        else:
            best_score = stand_pat

            if stand_pat >= beta:
                return stand_pat

            alpha = max(alpha, stand_pat)

        for move in moves:
            new_board = deepcopy(board)
            new_state = deepcopy(state)

            play_move(new_board, move, new_state)

            score = quiescence(
                new_board, new_state,
                alpha, beta, q_depth + 1
            )

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            if alpha >= beta:
                break

        return best_score

    # Black minimizes
    else:
        if in_check:
            best_score = float("inf")
        else:
            best_score = stand_pat

            if stand_pat <= alpha:
                return stand_pat

            beta = min(beta, stand_pat)

        for move in moves:
            new_board = deepcopy(board)
            new_state = deepcopy(state)

            play_move(new_board, move, new_state)

            score = quiescence(
                new_board, new_state,
                alpha, beta, q_depth + 1
            )

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if alpha >= beta:
                break

        return best_score


#implementing iterative deepening
def iterative_deepening(board, state, max_depth=5, time_limit=3):
    global stop_time

    moves = generate_legal_moves(board, state["turn"], state)

    if len(moves) == 0:
        return None, None, 0

    # Backup move in case time runs out early
    best_move = order_moves(board, moves, state)[0]
    best_score = evaluate_board(board)
    completed_depth = 0

    if time_limit is None:
        stop_time = None
    else:
        stop_time = time.monotonic() + time_limit

    try:
        for depth in range(1, max_depth + 1):
            check_time()

            move, score = find_best_move(board, state, depth)

            if move is not None:
                best_move = move
                best_score = score
                completed_depth = depth

            # Stop if a forced checkmate is found
            if abs(best_score) >= MATE_SCORE - 100:
                break

    except SearchTimeout:
        pass

    finally:
        stop_time = None

    return best_move, best_score, completed_depth
    