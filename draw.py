
from fen import generate_fen
from moves import generate_legal_moves, game_status
from board import get_coordinates, make_move


# insufficient material: neither player has enough material to deliver checkmate in certain positions
def insufficient_material(board):
    pieces = []
    bishop_colors = []

    for row in range(8):
        for col in range(8):
            piece = board[row][col]

            if piece == "--" or piece[1] == "K":
                continue

            pieces.append(piece[1])

            if piece[1] == "B":
                bishop_colors.append((row + col) % 2)

    # King vs king
    if len(pieces) == 0:
        return True

    # King and bishop/knight vs king
    if len(pieces) == 1:
        if pieces[0] in ["B", "N"]:
            return True

    # Only bishops on same-colored squares
    if len(bishop_colors) == len(pieces):
        if len(set(bishop_colors)) == 1:
            return True

    return False


#fifty move rule: 50 moves by each player without a pawn move or capture
def fifty_move_rule(state):
    return state["halfmove"] >= 100



def position_key(board, state):
    fen = generate_fen(board, state)
    parts = fen.split()

    if state["en_passant"] is not None:
        available = False

        moves = generate_legal_moves(
            board, state["turn"], state
        )

        for move in moves:
            row, col = get_coordinates(move[:2])
            end_row, end_col = get_coordinates(move[2:4])

            if board[row][col][1] == "P":
                if move[2:4] == state["en_passant"]:
                    if col != end_col:
                        if board[end_row][end_col] == "--":
                            available = True
                            break

        if not available:
            parts[3] = "-"

    return " ".join(parts[:4])

def record_position(board, state):
    key = position_key(board, state)

    state["history"].append(key)


def threefold_repetition(board, state):
    key = position_key(board, state)

    return state["history"].count(key) >= 3


def play_move(board, move, state):
    make_move(board, move, state)
    record_position(board, state)


def draw_reason(board, state):
    if insufficient_material(board):
        return "insufficient material"

    if fifty_move_rule(state):
        return "fifty-move rule"

    if threefold_repetition(board, state):
        return "threefold repetition"

    return None


def get_game_result(board, state):
    status = game_status(
        board, state["turn"], state
    )

    if status == "checkmate":
        return "checkmate"

    if status == "stalemate":
        return "stalemate"

    reason = draw_reason(board, state)

    if reason is not None:
        return "draw: " + reason

    return status