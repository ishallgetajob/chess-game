from fen import load_fen, START_FEN
from draw import record_position, play_move
from moves import generate_legal_moves
from threading import Thread
from copy import deepcopy
import search

ENGINE_NAME = "ChessEngine"
AUTHOR = "AIM"

board, state = load_fen(START_FEN)
record_position(board, state)

search_thread = None #will store background search process

#creating an o/p func
def send(message):
    print(message, flush=True)

#engine identification
def identify():
    send("id name " + ENGINE_NAME)
    send("id author " + AUTHOR)
    send("uciok")

#new game implementation
def new_game():
    global board, state

    board, state = load_fen(START_FEN)
    record_position(board, state)

def set_position(command):
    global board, state

    parts = command.split()

    if len(parts) < 2:
        return

    # Starting position
    if parts[1] == "startpos":
        new_board, new_state = load_fen(START_FEN)

    # Custom FEN position
    elif parts[1] == "fen":
        fen_string = " ".join(parts[2:8])
        new_board, new_state = load_fen(fen_string)

    else:
        return

    record_position(new_board, new_state)

    # Play the supplied moves
    if "moves" in parts:
        index = parts.index("moves")
        move_list = parts[index + 1:]

        for move in move_list:
            legal_moves = generate_legal_moves(
                new_board, new_state["turn"], new_state
            )

            if move not in legal_moves:
                send("info string Illegal move: " + move)
                return

            play_move(new_board, move, new_state)

    board = new_board
    state = new_state

#extract command values
def get_value(parts, name, default=None):
    if name in parts:
        index = parts.index(name)

        if index + 1 < len(parts):
            return int(parts[index + 1])

    return default

#calculating search limits
def get_search_limits(command):
    parts = command.split()

    depth = get_value(parts, "depth", 64)
    movetime = get_value(parts, "movetime")

    if movetime is not None:
        return depth, max(0, movetime / 1000 - 0.02)

    if "infinite" in parts:
        return depth, None

    if state["turn"] == "w":
        remaining = get_value(parts, "wtime")
        increment = get_value(parts, "winc", 0)
    else:
        remaining = get_value(parts, "btime")
        increment = get_value(parts, "binc", 0)

    if remaining is not None:
        moves_left = get_value(parts, "movestogo", 30)
        moves_left = max(1, moves_left)

        budget = remaining / moves_left
        budget += increment * 0.8

        budget = min(budget, remaining * 0.8)
        budget = max(0, budget - 20)

        return depth, budget / 1000

    if "depth" in parts:
        return depth, None

    return depth, 3

#creating the search worker
def search_worker(current_board, current_state,
                  depth, time_limit):

    move, score, completed_depth = search.iterative_deepening(
        current_board,
        current_state,
        depth,
        time_limit
    )

    if move is None:
        send("bestmove 0000")
        return

    # UCI scores are from the searching side's perspective
    if current_state["turn"] == "b":
        score = -score

    if abs(score) < search.MATE_SCORE - 100:
        send(
            f"info depth {completed_depth} "
            f"score cp {score} pv {move}"
        )
    else:
        send(f"info depth {completed_depth} pv {move}")

    send("bestmove " + move)

#stopping implementation
def stop_search():
    global search_thread

    if search_thread is not None:
        search.stop_event.set()
        search_thread.join()
        search_thread = None

#start searching
def start_search(command):
    global search_thread

    stop_search()

    depth, time_limit = get_search_limits(command)

    search.stop_event.clear()

    current_board = deepcopy(board)
    current_state = deepcopy(state)

    search_thread = Thread(
        target=search_worker,
        args=(
            current_board,
            current_state,
            depth,
            time_limit
        )
    )

    search_thread.start()

#creating a main uci loop
def uci_loop():
    while True:
        try:
            command = input().strip()

        except EOFError:
            stop_search()
            break

        if command == "":
            continue

        parts = command.split()
        action = parts[0]

        try:
            if action == "uci":
                identify()

            elif action == "isready":
                send("readyok")

            elif action == "ucinewgame":
                stop_search()
                new_game()

            elif action == "position":
                stop_search()
                set_position(command)

            elif action == "go":
                start_search(command)

            elif action == "stop":
                stop_search()

            elif action == "quit":
                stop_search()
                break

        except (ValueError, IndexError) as error:
            send("info string " + str(error))

            if __name__ == "__main__":
                uci_loop()