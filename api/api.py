from flask import Flask, jsonify, request
from flask_cors import CORS
from engine.core import create_board, update_game, generate_apple, default_board_size
from database.models import get_top_scores, add_score_entry
from datetime import datetime, timezone

app = Flask(__name__)
CORS(app)


game_state = {
    "player_position": (2, 2),
    "direction": "right",
    "board_size": default_board_size,
    "obstacles": [],
    "snake_body": [],
    "apple_position": (3, 3),
    "game_over": False
}
game_state["apple_position"] = generate_apple(game_state)
start_time = datetime.now(timezone.utc)

@app.route("/api/game/state", methods=["GET"])
def get_game_state():
    return jsonify({
        "player_position": game_state["player_position"],
        "snake_body": game_state["snake_body"],
        "apple_position": game_state["apple_position"],
        "board_size": game_state["board_size"],
        "game_over": game_state["game_over"]
    })

@app.route("/api/game/state", methods=["POST"])
def move_snake():
    data = request.get_json()
    direction = data.get("direction")

    if not direction:
        return jsonify({"error": "direction required"}), 400

    valid_keys = {'w': 'up', 'a': 'left', 's': 'down', 'd': 'right'}
    if direction in valid_keys:
        direction = valid_keys[direction]

    if game_state["game_over"]:
        return jsonify({
            "player_position": game_state["player_position"],
            "snake_body": game_state["snake_body"],
            "apple_position": game_state["apple_position"],
            "board_size": game_state["board_size"],
            "game_over": game_state["game_over"],
            "win": game_state.get("win", False),
            "direction": game_state["direction"],
            "score": len(game_state.get("snake_body", [])),
            "duration": (datetime.now(timezone.utc) - start_time).seconds,
            "nickname": game_state.get("nickname", "Anonymous")
        })

    print("API otrzymany kierunek:", direction)
    print("API aktualna pozycja:", game_state["player_position"])
    print("API cialo:", game_state["snake_body"])

    update_game(game_state, key=direction)

    print("API gra_over:", game_state["game_over"])

    if game_state["game_over"]:
        score = len(game_state.get("snake_body", []))
        duration = (datetime.now(timezone.utc) - start_time).seconds
        nickname = game_state.get("nickname", "Anonymous")
        add_score_entry(player_id=None, score=score, duration=duration, nickname=nickname)

    return jsonify({
        "player_position": game_state["player_position"],
        "snake_body": game_state["snake_body"],
        "apple_position": game_state["apple_position"],
        "board_size": game_state["board_size"],
        "game_over": game_state["game_over"],
        "win": game_state.get("win", False),
        "direction": game_state["direction"],
        "score": len(game_state.get("snake_body", [])),
        "duration": (datetime.now(timezone.utc) - start_time).seconds,
        "nickname": game_state.get("nickname", "Anonymous")
    })



@app.route("/api/game/reset", methods=["POST"])
def reset_game():
    global game_state, start_time
    start_time = datetime.now(timezone.utc)
    data = request.get_json()
    nickname = data.get("nickname", "Anonymous")
    size = data.get("board_size", default_board_size)
    size = max(5, min(size, 25))
    game_state = {
        "player_position": (size // 2, size // 2),
        "direction": "right",
        "board_size": (size, size),
        "obstacles": [],
        "snake_body": [],
        "apple_position": None,
        "game_over": False,
        "win": False,
        "nickname": nickname
    }
    game_state["apple_position"] = generate_apple(game_state)
    return jsonify({"message": "Game reset."})

@app.route("/api/highscores", methods=["GET"])
def get_highscores():
    scores = get_top_scores()
    return jsonify([
        {
            "nickname": s.get("nickname"),
            "score": s.get("score", 0),
            "date": s.get("date").strftime("%Y-%m-%d") if s.get("date") else "",
        }
        for s in scores
    ])

if __name__ == "__main__":
    app.run(debug=True)