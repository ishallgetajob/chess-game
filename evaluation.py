from tables import PIECE_TABLES, KING_END_TABLE
from moves import generate_moves

PIECE_VALUES = {
    "P": 100,
    "N": 320,
    "B": 330,
    "R": 500,
    "Q": 900,
    "K": 0
}

def evaluate_material(board):
    score = 0

    for row in board:
        for piece in row:

            if piece == "--":
                continue

            value = PIECE_VALUES[piece[1]]

            if piece[0] == "w":
                score += value
            else:
                score -= value

    return score


#main evaluation func
def evaluate_board(board):
    material = evaluate_material(board)
    position = evaluate_position(board)
    pawn_structure = evaluate_pawn_structure(board)
    mobility = evaluate_mobility(board)

    return material + position + pawn_structure + mobility

#check endgame
def is_endgame(board):
    material = 0

    for row in board:
        for piece in row:
            if piece == "--":
                continue

            if piece[1] in ["N", "B", "R", "Q"]:
                material += PIECE_VALUES[piece[1]]

    return material <= 2600

#calculating the positional scores
def evaluate_position(board):
    score = 0
    endgame = is_endgame(board)

    for row in range(8):
        for col in range(8):
            piece = board[row][col]

            if piece == "--":
                continue

            color = piece[0]
            piece_type = piece[1]

            if piece_type == "K" and endgame:
                table = KING_END_TABLE
            else:
                table = PIECE_TABLES[piece_type]

            if color == "w":
                score += table[row][col]
            else:
                score -= table[7 - row][col]

    return score

#implementing pawn structure evaluation
def evaluate_pawn_structure(board):
    score = 0

    for color in ["w", "b"]:
        pawn_files = [0] * 8
        penalty = 0

        for row in range(8):
            for col in range(8):
                if board[row][col] == color + "P":
                    pawn_files[col] += 1

        for col in range(8):
            count = pawn_files[col]

            if count == 0:
                continue

            # Doubled pawns
            if count > 1:
                penalty += (count - 1) * 15

            # Isolated pawns
            left = 0
            right = 0

            if col > 0:
                left = pawn_files[col - 1]

            if col < 7:
                right = pawn_files[col + 1]

            if left == 0 and right == 0:
                penalty += count * 10

        if color == "w":
            score -= penalty
        else:
            score += penalty

    return score

#implementing mobility
def evaluate_mobility(board):
    white_moves = len(generate_moves(board, "w"))
    black_moves = len(generate_moves(board, "b"))

    return (white_moves - black_moves) * 2