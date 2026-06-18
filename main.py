from engine.core import update_game, create_board, generate_apple
from ui.console_ui import render_board, get_user_input, ask_board_size, ask_username
from database.models import create_player, get_player_by_nickname, add_score_entry, update_high_score

import time

def main():
    username = ask_username()
    print(f"Witaj {username}")
    size = ask_board_size()

    #tworzenie albo znalezenie gracza w bazie
    player = get_player_by_nickname(username)
    if not player:
        player_id = create_player(username, size)
        print(f"Gracz {player_id} utworzony!")
    else:
        player_id = player["_id"]
        print(f"Gracz {player_id} wczytany!")

    state = {
        "player_position": (size[0] // 2, size[1] // 2),
        "direction": "right",
        "board_size": size,
        "obstacles": [],
        "game_over": False,
        "snake_body": [],
        "player_id": player_id,
    }

    state["apple_position"] = generate_apple(state)
    start_time = time.time()

    while not state["game_over"]:
        render_board(state)
        key = get_user_input()
        state = update_game(state, key)

    end_time = time.time()
    duration = round(end_time - start_time)
    score = len(state["snake_body"])

    #wynik
    if state.get("win"):
        print("🏆 YOU WIN! 🏆")
    else:
        print("💀 GAME OVER 💀")

    print(f"Your score: {score}")

    #zapis wyniku do bazy danych
    add_score_entry(state["player_id"], score, duration)

    #aktualizacja najlepszego wyniku
    if not player or score > player.get("high_score", 0):
        update_high_score(state["player_id"], score)
        print(f"Nowy rekord: {score}!")

if __name__ == "__main__":
    main()