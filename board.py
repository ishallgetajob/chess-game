from state import update_castling, update_en_passant, update_turn


def create_board(): #def is used to define a function in Python.
    board = [
        ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
        ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"],
        ["--", "--", "--", "--", "--", "--", "--", "--"],
        ["--", "--", "--", "--", "--", "--", "--", "--"],
        ["--", "--", "--", "--", "--", "--", "--", "--"],
        ["--", "--", "--", "--", "--", "--", "--", "--"],
        ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"],
        ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"]
    ]

    return board #Returns the chessboard to wherever the function was called.


def print_board(board): #function that receives the chessboard as a parameter and displays it
    for row in range(8):
        print(8 - row, end="  ")

        for col in range(8):
            print(board[row][col], end=" ")

        print()

    print("   a  b  c  d  e  f  g  h")


#converting square to coordinates (eg: e2 = (6,4)) 
def get_coordinates(square):
    col = "abcdefgh".index(square[0]) #square[0] vaneko 1st char i.e for eg "e"
    #.index finds the position of a character
    row = 8 - int(square[1]) #square[1] vaneko 2nd char for eg '2' of e2
    return row, col     #returns the coordinates of tuple

#for eg get_coordinates("e2") --> returns (6,4)

# converting coordinates to square
def get_square(row, col):
    letter = "abcdefgh"[col]
    number = 8 - row

    return letter + str(number)

#for eg get_square(6,4) --> returns e2
#cuz e ko index 4 which is col, 2 ko index 6 i.e (8-6=2)


#moving a piece
def make_move(board, move, state=None): #chessboard bata move ligyo as a parameter, suppose move ="e2"
    start_row, start_col = get_coordinates(move[:2])#current row&col ligyo after getting coordinates 
    #from the get_coordinate func of the piece that we're gon move i.e e2 ko r&c
   
    end_row, end_col = get_coordinates(move[2:4]) #move garne row&col ligyo i.e e2 to e4 move[2:4]

    piece = board[start_row][start_col] #suppose e2 ma hamro piece cha
    captured = board[end_row][end_col]

    # En passant capture
    if piece[1] == "P" and start_col != end_col:
        if captured == "--":
            board[start_row][end_col] = "--"

    if state is not None:
        update_castling(
            state, piece, move[:2], move[2:4], captured
        )

        update_en_passant(
            state, piece, start_row, end_row, start_col
        )

        update_turn(state, piece, captured)

    if piece[1] == "K" and abs(end_col - start_col) == 2: #abs returns absolute value of a no.

        if end_col == 6:
            board[start_row][5] = board[start_row][7] #kingside castling
            board[start_row][7] = "--"

        elif end_col == 2:
            board[start_row][3] = board[start_row][0]
            board[start_row][0] = "--"

    
    #promotion
    if piece[1] == "P" and len(move) == 5:
        piece = piece[0] + move[4].upper() #converts q to Q for eg
        # so instead of placing wP on e8, we place wQ

    board[end_row][end_col] = piece #e4 ma piece lane
    board[start_row][start_col] = "--" #e2 ma -- rakhdine
