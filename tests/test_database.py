import pytest
from database.db import client
from database.models import create_player, get_player_by_nickname, update_high_score, delete_player, add_score_entry, get_top_scores
from pymongo.errors import ServerSelectionTimeoutError

@pytest.fixture
def mongo_connection():
    try:
        from database.db import client
        client.admin.command("ping")
    except ServerSelectionTimeoutError:
        pytest.skip("MongoDB not running on localhost:27017")

# test polaczenia z baza
def test_database_connection(mongo_connection):
    try:
        result = client.admin.command("ping")
        assert result["ok"] == 1.0
    except Exception as e:
        pytest.fail(f"Połączenie z MongoDB nieudane: {e}")

#  FIXTURE
@pytest.fixture
def test_user(mongo_connection):
    nickname = "test_user"
    user = get_player_by_nickname(nickname)
    if user:
        delete_player(user["_id"])
    player_id = create_player(nickname)
    return player_id, nickname

# --- TESTY CRUD ---

# test tworzenia nowego gracza i poprawny odczyt po nicku
def test_create_and_get_player_success(mongo_connection ,test_user):
    player_id, nickname = test_user
    player = get_player_by_nickname(nickname)
    assert player is not None
    assert player["nickname"] == nickname

# test czy nie istnieje gracz z nieistniejacym nickiem
def test_get_player_by_name_not_found(mongo_connection):
    player = get_player_by_nickname("nick_ktorego_nie_ma")
    assert player is None

# test aktualizacji wyniku gracza
def test_update_high_score_success(mongo_connection ,test_user):
    player_id, _ = test_user
    update_result = update_high_score(player_id, 999)
    assert update_result.modified_count == 1

# test aktualizacji gracza o tym samym wyniku
def test_update_high_score_no_change(mongo_connection ,test_user):
    player_id, _ = test_user
    update_high_score(player_id, 1000)
    update_result = update_high_score(player_id, 1000)
    assert update_result.modified_count == 0

# test dodania wyniku do historii gier
def test_add_score_entry_success(mongo_connection ,test_user):
    player_id, _ = test_user
    result = add_score_entry(player_id, score=123, duration=25)
    assert result.acknowledged is True

# test dodania drugiego wyniku dla tego samego gracza
def test_add_score_entry_multiple(mongo_connection ,test_user):
    player_id, _ = test_user
    add_score_entry(player_id, score=50, duration=10)
    result = add_score_entry(player_id, score=75, duration=15)
    assert result.acknowledged is True

# test pobierania listy najlepszych wynikow
def test_get_top_scores_returns_list(mongo_connection):
    scores = get_top_scores()
    assert isinstance(scores, list)

# test limitu liczby wyswietlania
def test_get_top_scores_limit(mongo_connection):
    scores = get_top_scores()
    assert len(scores) <= 10

# test usuniecia gracza
def test_delete_player_success(mongo_connection ,test_user):
    player_id, _ = test_user
    delete_result = delete_player(player_id)
    assert delete_result.deleted_count == 1

# test proby usuniecia gracza ktory juz nie istnieje
def test_delete_player_nonexistent(mongo_connection):
    fake_id = "64e9d0533fdd03f5e2cabcde"  # zakładamy że nie istnieje
    result = delete_player(fake_id)
    assert result.deleted_count == 0