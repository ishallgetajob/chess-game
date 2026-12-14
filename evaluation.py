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
    score = evaluate_material(board)

    return score