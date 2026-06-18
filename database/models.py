from database.db import players_collection, scores_collection
from datetime import datetime
from bson.objectid import ObjectId

def create_player(nickname, board_size=(5,5)):
    """
    tworzy nowego gracza.
    """
    player={
        "nickname": nickname,
        "high_score": 0,
        "board_size": board_size
    }
    result = players_collection.insert_one(player)
    return str(result.inserted_id)

def get_player_by_nickname(nickname):
    """
    zwraca gracza na podstawie jego nicku.
    """
    return players_collection.find_one({"nickname": nickname})

def update_high_score(player_id, new_score):
    """
    aktualizacja wyniku na jego najwyzszy wynik.
    """
    return players_collection.update_one(
        {"_id": ObjectId(player_id)},
        {"$set": {"high_score": new_score}},
    )

def delete_player(player_id):
    """
    usuwa gracza na podstawie jego id.
    """
    return players_collection.delete_one({"_id": ObjectId(player_id)})

def add_score_entry(player_id, score, duration, nickname=None):
    """
    dodaje nowy wpis do wynikow gracza.
    """
    score_data = {
        "player_id": ObjectId(player_id) if player_id else None,
        "nickname": nickname,
        "score": score,
        "duration": duration,
        "date": datetime.utcnow(),
    }
    return scores_collection.insert_one(score_data)

def get_top_scores(limit=10):
    """
    zwraca liste najlepszych wynikow w grze.
    """
    return list(scores_collection.find().sort([("score", -1)]).limit(limit))