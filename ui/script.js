const boardElement = document.getElementById("game-board")
const statusElement = document.getElementById("status")

let BOARD_WIDTH = 10;
let BOARD_HEIGHT = 10;

function startGame(){
    const nickname = document.getElementById("nickname").value;
    const boardSize = parseInt(document.getElementById("board-size").value);

    if (!nickname || isNaN(boardSize) || boardSize < 5 || boardSize > 25){
        alert("Podaj poprawny nick lub rozmiar planszy")
        return;
    }

    BOARD_SIZE = boardSize;

    fetch("http://localhost:5000/api/game/reset",{
        method: "POST",
        headers: { "Content-Type": "application/json"},
        body: JSON.stringify({nickname, board_size: boardSize})
    })
        .then(() => {
            document.getElementById("start-screen").style.display = "none";
            document.getElementById("game-container").style.display = "block";
            resetGame();
        });
}

function loadHighScores(){
    fetch("http://localhost:5000/api/highscores")
        .then(res => res.json())
        .then(data => {
           const list = document.getElementById("scores-list");
           list.innerHTML =`
           <h3>🏆 Najlepsze wyniki: 🏆</h3>
           <ul>
            ${data.map(entry =>
           `<li><strong>${entry.nickname ?? "Anonymous"}</strong>: ${entry.score ?? 0} pkt</li>`
           ).join("")}
           </ul>
           `;
        });
}

function drawBoard(state) {
  const width = state.board_size[0];
  const height = state.board_size[1];

  boardElement.style.gridTemplateColumns = `repeat(${width}, 30px)`;
  boardElement.style.gridTemplateRows = `repeat(${height}, 30px)`;

  boardElement.innerHTML = "";

  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const cell = document.createElement("div");
      cell.className = "cell";

      if (state.player_position[0] === x && state.player_position[1] === y) {
        cell.classList.add("head");
      } else if (state.snake_body.some(seg => seg[0] === x && seg[1] === y)) {
        cell.classList.add("snake");
      } else if (state.apple_position[0] === x && state.apple_position[1] === y) {
        cell.classList.add("apple");
      }

      boardElement.appendChild(cell);
    }
  }
}


function fetchState(){
    fetch("http://localhost:5000/api/game/state")
        .then(res => res.json())
        .then(data => {
            [BOARD_WIDTH, BOARD_HEIGHT] = data.board_size;
            drawBoard(data)

            if (data.game_over){
                let message = "💀 Game Over 💀"
                if (data.nickname && data.score !== undefined && data.duration !== undefined){
                    message += `\n${data.nickname} - wynik: ${data.score}, czas: ${data.duration}s`;
                }
                statusElement.textContent = message;
            } else{
                statusElement.textContent = "";
            }
        });
}

function sendMove(direction){
    fetch("http://localhost:5000/api/game/state", {
       method: "POST",
        headers: { "Content-Type": "application/json"},
        body: JSON.stringify({direction})
    })
        .then(res => res.json())
        .then(data => {
            console.log("stan po ruchu", data);
            drawBoard(data);
            if (data.game_over){
                statusElement.textContent = `💀 GAME OVER 💀\nNick: ${data.nickname}\nScore: ${data.score}\nTime: ${data.duration}s`;
            }
        });
}

function resetGame(){
    const nickname = document.getElementById("nickname").value;
    const boardSize = parseInt(document.getElementById("board-size").value);

    fetch("http://localhost:5000/api/game/reset", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({nickname, board_size: boardSize})
    })
    .then(() => {
        fetchState();
        statusElement.textContent = "";
    });
}

function goHome(){
    document.getElementById("game-container").style.display = "none";
    document.getElementById("start-screen").style.display = "block";
}

document.addEventListener("keydown", (e) => {
    const map = {
        "w": "up",
    "a": "left",
    "s": "down",
    "d": "right",
    "ArrowUp": "up",
    "ArrowLeft": "left",
    "ArrowRight": "right",
    "ArrowDown": "down"
    };
    const direction = map[e.key];
    if (direction) {
        sendMove(direction);
    }
});

