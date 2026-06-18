import pytest
from api.api import app

@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client

def test_game_reset(client):
    # Wysyłamy POST /reset z pustym JSON-em
    response = client.post("/api/game/reset", json={"board_size": 10})
    assert response.status_code == 200
    assert response.get_json()["message"] == "Game reset."

    # Sprawdzamy czy gra się nie zakończyła
    state = client.get("/api/game/state").get_json()
    assert state["game_over"] is False
    assert isinstance(state["player_position"], list) or isinstance(state["player_position"], tuple)
