default_board_size = (5,5)
import random

def create_board(size):
    """
    tworzenie tarczy do gry
    """
    width, height = size
    return [[None for _ in range(width)] for _ in range(height)]

def move_object(position, direction, delta_time=1.0):
    """
    poruszanie weza
    poruszanie jest jak w kazdej grze w obecnych czasach (nie wliczajac do tego gier typu "League of legends").
    poruszanie z predkoscia jedna jednostka na sekunde.
    """
    x, y = position
    if direction == "up":
        y -= 1
    elif direction == "down":
        y += 1
    elif direction == "left":
        x -= 1
    elif direction == "right":
        x += 1
    return (int(x),int(y))

    '''
    move = delta_time
    if direction == 'up':
        return (x, y - move)
    elif direction == 'left':
        return (x - move, y)
    elif direction == 'right':
        return (x + move, y)
    elif direction == 'down':
        return (x, y + move)
        '''

def update_direction(current_direction, new_direction):
    opposites = {
        'up': 'down',
        'down': 'up',
        'left': 'right',
        'right': 'left'
    }
    print("zmiana kierunku:", current_direction, "→", new_direction) #test do debugowania

    if new_direction and new_direction != opposites[current_direction]:
        return new_direction
    return current_direction





def at_border(position, board_size=(5, 5)):
    """
    sprawdza czy pozycja dotyka scian.
    na razie zakladamy ze sciany to krawedzie planszy.
    """
    x, y = position
    return x == 0 or x == board_size[0] - 1 or y == 0 or y == board_size[1] - 1

def check_collisions(pos1, pos2, board_size=(5, 5)):
    """
    sprawdzamy kolizje:
    przypadek 1 -> wejscie weza w sciane
    przypadek 2 -> (w pozniejszej fazie) waz wejdzie w samego siebie
    """
    if at_border(pos1, board_size):
        return True
    return pos1 == pos2

def generate_apple(state):
    """
    generowanie jablka.
    jesli jablko nie ma gdzie sie pojawic dodano napis "YOU WIN"
    """
    width, height = state['board_size']
    snake_body = state.get("snake_body", [])
    forbidden = set(snake_body + [state["player_position"]])

    available_positions = [
        (x, y) for x in range(1, width - 1)
               for y in range(1, height - 1)
               if (x, y) not in forbidden
    ]

    if not available_positions:
        state["game_over"] = True
        state["win"] = True
        return None

    return random.choice(available_positions)

def update_game(state, key=None, delta_time=1.0):
    """
    aktualizacja stanow gry.
    funkcja wykonuje:
    oblicza pozycje gracza.
    sprawdza czy pozycja dotyka sciany.
    sprawdza czy nastepuje kolizja z obiektem.
    aktualizacja gry, powiadomienie o ewentualnym przegraniu gry.
    dodano aktualizacje z jablkami.
    """

    if key in ['w', 'a', 's', 'd']:
        valid_keys = {'w': 'up', 'a': 'left', 's': 'down', 'd': 'right'}
        key = valid_keys[key]
    state["direction"] = update_direction(state["direction"], key)

    new_pos = move_object(state["player_position"], state["direction"], delta_time)

    print("CORE Current pos:", state["player_position"])
    print("CORE New pos:", new_pos)
    print("CORE Board size:", state["board_size"])
    print("CORE Border check:", at_border(new_pos, state["board_size"]))
    print("CORE Snake body:", state.get("snake_body"))

    if at_border(new_pos, state["board_size"]):
        state["game_over"] = True

    for obstacle in state.get("obstacles", []):
        if new_pos == obstacle:
            state["game_over"] = True

    # zjedzenie jablka
    if new_pos == state.get("apple_position"):
        body = state.get("snake_body", [])
        body.insert(0, state["player_position"])
        state["snake_body"] = body
        state["apple_position"] = generate_apple(state)
    else:
        body = state.get("snake_body", [])
        if body:
            body.insert(0, state["player_position"])
            body.pop()
            state["snake_body"] = body

    #kolizja z wlasnym cialem
    if new_pos in state.get("snake_body", []):
        state["game_over"] = True

    state["player_position"] = new_pos
    return state