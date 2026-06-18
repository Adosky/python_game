#kompletnie zmienione testy poniewaz duzo zmienilem w core.py

import pytest
from engine.core import move_object, create_board, at_border, check_collisions, update_game as updates_game, default_board_size, update_direction, generate_apple

    #test domyslnego tworzenia planszy o rozmiarach 5x5
def test_create_board_default():
    board = create_board(default_board_size)
    assert len(board) == 5
    assert all(len(row) == 5 for row in board)

    #test tworzenia planszy o niestandardowych rozmiarach
def test_create_board_custom():
    board = create_board((3, 4))
    assert len(board) == 4
    assert all(len(row) == 3 for row in board)

    #test ruchu gracza o jedna jednostke w gore
def test_move_object_up():
    assert move_object((3, 3), 'up') == (3, 2)

    #test poruszania gracza z wiekszym przyspieszeniem niz 1 jednostka na sekunde
def test_move_object_with_speed():
    assert move_object((3, 3), 'right', delta_time=2) == (4, 3)

    #test zmiany kierunku z w (up) na a (left)
def test_update_direction_valid():
    assert update_direction('up', 'left') == 'left'

    #test blokady aby nie mozna bylo zmienic kierunku z a (left) na d (right)
def test_update_direction_block_reverse():
    assert update_direction('left', 'right') == 'left'

    #test kolizji z gorna czescia planszy
def test_at_border_top():
    assert at_border((2, 0)) is True

    #test braku kolizji gdy gracz jest wewnatrz planszy
def test_at_border_inside():
    assert at_border((2, 2)) is False

    #test wykrycia kolizji z krawedziami planszy
def test_check_collisions_wall():
    assert check_collisions((0, 2), (3, 3), default_board_size) is True

    #test kolizji pomiedzy dwoma obietkami na tej samej pozycji
def test_check_collisions_objects():
    assert check_collisions((2, 2), (2, 2), default_board_size) is True

    #test czy gra nie konczy sie po ruchu w prawo ktory nie powoduje zadnych kolizji
def test_update_game_no_collision():
    state = {
        "player_position": (2, 2),
        "direction": "right",
        "board_size": default_board_size,
        "obstacles": [],
        "game_over": False
    }
    updated = updates_game(state)
    assert updated["player_position"] == (3, 2)
    assert updated["game_over"] is False

    #test czy gra konczy sie po ruchu w prawo i napotkaniu krawedzi
def test_update_game_hit_wall():
    state = {
        "player_position": (default_board_size[0] - 2, 2),
        "direction": "right",
        "board_size": default_board_size,
        "obstacles": [],
        "game_over": False
    }
    updated = updates_game(state)
    assert updated["player_position"] == (4, 2)
    assert updated["game_over"] is True

    #test kolizji z wlasnym cialem
def test_update_game_collision_with_self():
    state = {
        "player_position": (3, 2),  # glowa
        "direction": "left",  # ruch w lewo -> trafi w cialo
        "board_size": (5, 5),
        "obstacles": [],
        "snake_body": [(2, 2), (1, 2), (1, 1), (2, 1), (3, 1), (3, 2)],
        "apple_position": (0, 0),
        "game_over": False
        }

    updated_state = updates_game(state)
    assert updated_state["game_over"] is True

    #test generowania sie jablka w wolnym miejscu
def test_generate_apple_on_free_space():
    state = {
        "player_position": (2, 2),
        "snake_body": [(1, 1), (1, 2), (1, 3)],
        "board_size": (5, 5),
        "game_over": False
    }
    apple = generate_apple(state)
    assert apple is not None
    assert apple != state["player_position"]
    assert apple not in state["snake_body"]
    assert state.get("game_over") is not True

    #test gdy cala plansza jest zajeta przez weza gracza
def test_generate_apple_when_no_space_left():
    state = {
        "player_position": (2, 2),
        "snake_body": [(x, y) for x in range(1, 4) for y in range(1, 4) if (x, y) != (2, 2)],
        "board_size": (5, 5),
        "game_over": False
    }
    apple = generate_apple(state)
    assert apple is None
    assert state["game_over"] is True
    assert state["win"] is True

    #test uklad kartezjanski ruch w prawo (os x)
def move_right_kartezjanski():
    assert move_object((1,1), 'right') == (2,1)

    #test uklad kartezjanski ruch w dol (os y)
def move_down_kartezjanski():
    assert move_object((2,2), 'down') == (2,3)