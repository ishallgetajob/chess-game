from state import create_state

START_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


def load_fen(fen):
    parts = fen.split() #split the fen string

    board = []
    rows = parts[0].split("/") #separates the piece placement into eight rows

    for row in rows:
        new_row = []

        for char in row:
            if char.isdigit(): #.isdigit() checks whether a character is a digit.
                for i in range(int(char)):
                    new_row.append("--")

            elif char.isupper():
                new_row.append("w" + char)

            else:
                new_row.append("b" + char.upper())

        board.append(new_row)

    state = create_state()

    state["turn"] = parts[1]

    for right in state["castling"]:
        state["castling"][right] = right in parts[2]

    if parts[3] == "-":
        state["en_passant"] = None
    else:
        state["en_passant"] = parts[3]

    state["halfmove"] = int(parts[4])
    state["fullmove"] = int(parts[5])

    return board, state



def generate_fen(board, state):
    rows = []

    for row in board:
        fen_row = ""
        empty = 0

        for piece in row:
            if piece == "--":
                empty += 1

            else:
                if empty > 0:
                    fen_row += str(empty)
                    empty = 0

                if piece[0] == "w":
                    fen_row += piece[1]
                else:
                    fen_row += piece[1].lower()

        if empty > 0:
            fen_row += str(empty)

        rows.append(fen_row)

    placement = "/".join(rows) #combines strings using a separator

    castling = ""

    for right in "KQkq":
        if state["castling"][right]:
            castling += right

    if castling == "":
        castling = "-"

    en_passant = state["en_passant"]

    if en_passant is None:
        en_passant = "-"

    fen = placement + " " + state["turn"]
    fen += " " + castling
    fen += " " + en_passant
    fen += " " + str(state["halfmove"])
    fen += " " + str(state["fullmove"])

    return fen