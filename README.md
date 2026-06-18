# s30109-pyhon-game

# 🎮🎮🎮 Snake game 🎮🎮🎮

![CI](https://github.com/s30109/s30109-python-game/actions/workflows/ci.yml/badge.svg)

Prosty prototyp gry pythona, umożliwia poruszanie się po planszy, której można wybrać rozmiar od 5 do 25.

# Funkcjonalość:
- ruch gracza, klawiszami 'w', 'a', 's', 'd'
- koniec gry poprzez dotknięcie ściany
- możliwość wyboru rozmiaru planszy (5 - 25)
- testy z wykorzystaniem pytest
- zapis wynikow do chmury MongoDB

# CI/CD Status 
GITHUB ACTIONS, wykorzystuje self-hosted skonfigurowany na systemie Windows.
Runner uruchamia testy automatecznie po każdym pushu.

## Jak uruchomić
1. Sklonuj repozytorium i uruchom projekt (np. w PyCharm).
2. W terminalu (będąc w folderze projektu) uruchom:
    ```bash
    python main.py
    ```
3. Jeśli chcesz korzystać z bazy danych, utwórz plik `.env` w katalogu głównym projektu:
    ```
    MONGO_URL=mongodb+srv://<user>:<password>@<cluster>.mongodb.net/?retryWrites=true&w=majority&appName=your-app
    ```
    - Przykładowy plik `.env.example` możesz skopiować i uzupełnić danymi.


# Struktura projektu:
<pre>
project_root/
├── engine/
│    ├── __init__.py
│    └── core.py
│
├── ui/
│   ├── __init__.py
│   ├── index.html
│   ├── script.js
│   ├── style.css
│   └── console_ui.py 
│
├── tests/
│    ├── test_database.py
│    ├── test_api.py
│    └── test_engine.py 
│
├── database/          
│   ├── __init__.py
│   ├── db.py
│   └── models.py
│
├── api/
│   └── api.py
│
├── main.py 
├── README.md
├── Python.pptx
├── nagranie.mkv
└── requirements.txt
</pre>


---

**Masz pytania?**  
Napisz do mnie lub stwórz issue!
