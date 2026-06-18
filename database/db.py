from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
client = MongoClient(MONGO_URL, server_api=ServerApi('1'))

#  test połączenia
try:
    client.admin.command('ping')
    print("✅ Połączono z MongoDB Atlas.")
except Exception as e:
    print("❌ Błąd połączenia z MongoDB:", e)

# Inicjalizacja bazy i kolekcji
db = client["snake_game"]
players_collection = db["players"]
scores_collection = db["scores"]
