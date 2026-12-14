from board import get_square, get_coordinates, make_move

def inside_board(row, col):
    return 0 <= row<8 and 0<= col<8 #so that our pieces dont move outside of the board


#pawn moves
def pawn_moves(board, row, col, state=None):
    moves = []
    color = board[row][col][0]

    if color == "w":
        direction = -1 #while moves upward
        start_row = 6 #row of a white pawn, can move twice
    else:
        direction = 1 #black moves downward
        start_row = 1 #row of a black pawn, can move twice

    new_row = row + direction

    if inside_board(new_row, col):
        if board[new_row][col] == "--":
            moves.append((new_row, col))

            if row == start_row:
                if board[row + 2 * direction][col] == "--": #if the dest position is vacant
                    moves.append((row + 2 * direction, col)) #it can move one more step ahead

    for new_col in [col - 1, col + 1]: #can move diagonally if the diagonal elements is not the same color
        if inside_board(new_row, new_col):
            target = board[new_row][new_col]

            if target != "--" and target[0] != color:
                moves.append((new_row, new_col))

             # En passant
            elif state is not None and target == "--":
                square = get_square(new_row, new_col) #converts possible diagonal dest into chess notation

                if square == state["en_passant"]: #Checks whether that destination matches the stored en passant target
                    enemy = opposite_color(color)

                    if board[row][new_col] == enemy + "P": #Makes sure that an opponent's pawn actually exists beside our pawn
                        moves.append((new_row, new_col))

    return moves

#KNIGHT
def knight_moves(board, row, col):
    moves = [] #empty list to store possible moves
    color = board[row][col][0]

    directions = [
        (-2, -1), (-2, 1),
        (-1, -2), (-1, 2),
        (1, -2), (1, 2),
        (2, -1), (2, 1)
    ] #all 8 possible movements by a knight
    #eg (-2, -1) vaneko 2 steps mathi 1 step left for white, 2 steps tala 1 step left for black

    

    for dr, dc in directions: #dr means change in row, dc change in column
        new_row = row + dr
        new_col = col + dc

        if inside_board(new_row, new_col):
            target = board[new_row][new_col]

            if target == "--" or target[0] != color: #The destination must either be empty or contain an opponent's piece.
                moves.append((new_row, new_col))

    return moves

#rook, bishop and queen moves
#they have similar logic i.e arko piece encounter nagaresamma ki ta board ko edge reach nagare samma 
# they keep moving on the particular direction
# so a common func will be used i.e sliding_moves()

def sliding_moves(board, row, col, directions):
    moves = []
    color = board[row][col][0]

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        while inside_board(new_row, new_col): #keeps moving in th same direction
            target = board[new_row][new_col]

            if target == "--":
                moves.append((new_row, new_col))
            else:
                if target[0] != color:
                    moves.append((new_row, new_col))

                break #if target ma aafnei piece cha vane move ma append nagarne and stop the loop

            new_row += dr
            new_col += dc

    return moves



def rook_moves(board, row, col):
    directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ] #can only move straight

    return sliding_moves(board, row, col, directions)


def bishop_moves(board, row, col):
    directions = [
        (-1, -1), (-1, 1),
        (1, -1), (1, 1)
    ]#can only move diagonally

    return sliding_moves(board, row, col, directions)


def queen_moves(board, row, col):
    return rook_moves(board, row, col) + bishop_moves(board, row, col) #can move both straight and diagonal so summing up



#king moves
def king_moves(board, row, col):
    moves = []
    color = board[row][col][0]

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if inside_board(new_row, new_col):
            target = board[new_row][new_col]

            if target == "--" or target[0] != color:
                moves.append((new_row, new_col))

    return moves


#all possible moves
def generate_moves(board, color, state=None):
    all_moves = [] #stores all possible moves

    for row in range(8): #loop through all 64 squares
        for col in range(8):
            piece = board[row][col]  #eg piece=bQ then piece[0]="w", piece[1]="Q"

            if piece == "--" or piece[0] != color:
                continue

            if piece[1] == "P":
                moves = pawn_moves(board, row, col, state)

            elif piece[1] == "N":
                moves = knight_moves(board, row, col)

            elif piece[1] == "R":
                moves = rook_moves(board, row, col)

            elif piece[1] == "B":
                moves = bishop_moves(board, row, col)

            elif piece[1] == "Q":
                moves = queen_moves(board, row, col)

            elif piece[1] == "K":
                moves = king_moves(board, row, col)

                if state is not None:
                    moves += castling_moves(board, color, state)

            for new_row, new_col in moves:
                start = get_square(row, col)
                end = get_square(new_row, new_col)

                if piece[1] == "P" and new_row in [0, 7]: #in keyword le list vitra tyo value cha ki nai vanera check garcha
                    for promotion in ["q", "r", "b", "n"]: #loop runs 4 times with diff promotions each time
                        all_moves.append(start + end + promotion)
                else:
                    all_moves.append(start + end)

    return all_moves



def opposite_color(color): #returns the opp's colour
    if color == "w":
        return "b"
    else:
        return "w"


def find_king(board, color): #finding the king's current sqr position
    for row in range(8):
        for col in range(8):
            if board[row][col] == color + "K":
                return get_square(row, col)

    return None



def is_in_check(board, color): #check whether the king is in check or not
    king = find_king(board, color)

    if king is None:
        return True

    row, col = get_coordinates(king)
    enemy = opposite_color(color)

    return is_square_attacked(board, row, col, enemy)


#generating legal moves
def generate_legal_moves(board, color, state=None):
    legal_moves = []
    possible_moves = generate_moves(board, color, state)

    for move in possible_moves:
        row, col = get_coordinates(move[2:4])

        if board[row][col] == opposite_color(color) + "K": #if we can attack the opp king
            continue

        temp_board = []

        for row in board:
            temp_board.append(row.copy()) #temp copy of each row 

        make_move(temp_board, move) #performs move in temp board

        if not is_in_check(temp_board, color): #if king is not in check then we consider it legal move and it is appended to  the legal_move list
            legal_moves.append(move)

    return legal_moves



#checkmate and stalemate
#checkmate = king in check + no legal moves
#stalemate = king not in check + no legal moves
def game_status(board, color, state=None):
    legal_moves = generate_legal_moves(board, color, state)

    if len(legal_moves) == 0:
        if is_in_check(board, color):
            return "checkmate"
        else:
            return "stalemate"

    if is_in_check(board, color):
        return "check"

    return "playing"



def is_square_attacked(board, row, col, enemy): #enemy = colour of the attacking piece
    for r in range(8):
        for c in range(8):
            piece = board[r][c]

            if piece == "--" or piece[0] != enemy:
                continue

            if piece[1] == "P":
                if enemy == "w":
                    direction = -1
                else:
                    direction = 1

                attacks = [
                    (r + direction, c - 1),
                    (r + direction, c + 1)
                ]

            elif piece[1] == "N":
                attacks = knight_moves(board, r, c)

            elif piece[1] == "R":
                attacks = rook_moves(board, r, c)

            elif piece[1] == "B":
                attacks = bishop_moves(board, r, c)

            elif piece[1] == "Q":
                attacks = queen_moves(board, r, c)

            elif piece[1] == "K":
                attacks = king_moves(board, r, c)

            if (row, col) in attacks:
                return True

    return False


#checking white or black castling
def castling_moves(board, color, state):
    moves = []
    rights = state["castling"]
    enemy = opposite_color(color)

    if color == "w":
        row = 7
        kingside = "K"
        queenside = "Q"
    else:
        row = 0
        kingside = "k"
        queenside = "q"

    if board[row][4] != color + "K":
        return moves

    if is_in_check(board, color):
        return moves

    if rights[kingside]:
        if board[row][7] == color + "R":
            if board[row][5] == "--" and board[row][6] == "--":
                if not is_square_attacked(board, row, 5, enemy):
                    if not is_square_attacked(board, row, 6, enemy):
                        moves.append((row, 6))

    if rights[queenside]:
        if board[row][0] == color + "R":
            if board[row][1] == "--" and board[row][2] == "--" and board[row][3] == "--":
                if not is_square_attacked(board, row, 3, enemy):
                    if not is_square_attacked(board, row, 2, enemy):
                        moves.append((row, 2))

    return moves