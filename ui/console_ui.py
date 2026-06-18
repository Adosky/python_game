from engine.core import create_board
from colorama import Fore, Style, Back, init
init(autoreset=True)

def ask_username():
    while True:
        username = input("Podaj swoja nazwe uzytkownika: ").strip()
        if username:
            return username
        print("Nazwa uzytkownika nie moze byc pusta")

def ask_board_size():
    while True:
        try:
            size = int(input("Wybierz rozmiar planszy (5-25): "))
            if 5 <= size <= 25:
                return (size, size)
            else:
                print("Podaj wartość z przedziału 5–25.")
        except ValueError:
            print("To nie jest liczba!")


def render_board(state):
    board = create_board(state["board_size"])

    # jablko
    ax, ay = map(int, state["apple_position"])
    board[ay][ax] = Back.RED + "  " + Style.RESET_ALL

    # glowa
    px, py = map(int, state["player_position"])
    board[py][px] = Back.LIGHTGREEN_EX + "  " + Style.RESET_ALL

    # cialo
    for sx, sy in state.get("snake_body", []):
        board[int(sy)][int(sx)] = Back.GREEN + "  " + Style.RESET_ALL

    # plansza
    for row in board:
        print("".join((cell if cell else Back.LIGHTBLUE_EX + "  " + Style.RESET_ALL) for cell in row))


def get_user_input():
    from sys import stdin
    print("Podaj kierunek (w/a/s/d): ", end="")
    return stdin.readline().strip()
