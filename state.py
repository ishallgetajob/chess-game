def create_state():
    state = {
        "castling": {
            "K": True, #true means the castling right still exists, doesnt mean it is currently possible tho
            "Q": True,
            "k": True,
            "q": True
        }
    }


    return state

#this func removes castling rights whenever the king or rook moves
def update_castling(state, piece, start, end, captured):
    rights = state["castling"]

    if piece == "wK":
        rights["K"] = False
        rights["Q"] = False #means white permanently loses both sides castling rights

    elif piece == "bK":
        rights["k"] = False #means black permanently loses both sides castling rights
        rights["q"] = False

    if piece == "wR":
        if start == "h1":
            rights["K"] = False
        elif start == "a1":
            rights["Q"] = False

    elif piece == "bR":
        if start == "h8":
            rights["k"] = False
        elif start == "a8":
            rights["q"] = False

    if captured == "wR":
        if end == "h1":
            rights["K"] = False
        elif end == "a1":
            rights["Q"] = False

    elif captured == "bR":
        if end == "h8":
            rights["k"] = False
        elif end == "a8":
            rights["q"] = False