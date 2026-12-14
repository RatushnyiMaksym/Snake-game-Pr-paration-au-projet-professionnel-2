# Snake Game (`pygame-ce` + `pygame_gui`)

A desktop Snake game built with Python, `pygame-ce`, and `pygame_gui`, featuring panel-based UI navigation, custom maps (wrapping and bordered with obstacles), four difficulty levels, live score/timer HUD, sound effects, and quick restart.

---

## Features

* **Multi-Panel UI & Navigation:** Smooth flow between the Home screen (`HomePanel`), Level Selection (`LevelPanel`), and Gameplay (`GamePanel`), including a back button (`←`) and keyboard shortcuts.
* **Difficulty & Scoring System:** Four difficulty levels (`1`–`4`) with input restricted to `1`–`4`, faster movement multipliers as difficulty increases, and higher point rewards per fruit at higher difficulties.
* **Four Distinct Maps:**
  * **Map 1 (`20x20`, Wrapping):** Open classic arena where crossing an edge wraps the snake to the opposite side.
  * **Map 2 (`20x20`, Bordered):** Closed arena where outer border tiles act as solid obstacles.
  * **Map 3 (`24x24`, Wrapping):** Multi-lane layout with vertical dividers, upper-right pocket, and staggered obstacles around a clear center spawn.
  * **Map 4 (`25x25`, Bordered):** Closed arena with outer frontier walls, corner L-brackets, side bars, and top/bottom T-pillars.
* **Safe Fruit Spawning:** Fruit spawns only on unoccupied, non-obstacle cells—including after frontier border obstacles are registered on closed maps.
* **HUD & Audio:** Live score (`Score : X`) and elapsed time (`Time : MM:SS`), sound effects on eating and game over (`eat`, `death`), and instant board/timer reset with `R` after game over.

---

## Project Structure

```text
Snake-game-Pr-paration-au-projet-professionnel-2/
├── main/
│   ├── main.py                  # Entry point; configures sys.path, initializes pygame, starts Windows
│   ├── game.py                  # Core Game controller, state machine, movement loop, collisions, rules
│   ├── map.py                   # Map definitions (dimensions, wrapping, obstacles, rendering)
│   ├── snake.py                 # Snake state, direction handling, movement, and rendering
│   ├── fruit.py                 # Fruit spawning on valid free cells and rendering
│   ├── static/
│   │   ├── Theme.json           # pygame_gui theme, colors, rounded shapes, and font rules
│   │   └── fonts/
│   │       └── Itim/
│   │           └── Itim-Regular.ttf
│   ├── ui/
│   │   ├── windows.py           # Main window, event dispatch, pygame_gui manager, render loop
│   │   ├── panelFactory.py      # Creates and shows panels based on navigation state
│   │   ├── homePanel.py         # Home screen UI
│   │   ├── levelPanel.py        # Map selection, player name (pseudo), and difficulty (1-4) input
│   │   └── gamePanel.py         # Score/timer HUD, board scaling/rendering, game-over & restart logic
│   └── utils/
│       └── buttonMaker.py       # Helper for creating styled pygame_gui buttons
└── README.md

## Setup & Running

### Prerequisites

* **Python 3.10+** (tested with Python 3.13)
* **Git** (optional, if cloning the repository)

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd Snake-game-Pr-paration-au-projet-professionnel-2

### 2. Create and Activate a Virtual Environment

python -m venv .venv
.\.venv\Scripts\Activate.ps1

### 3. Install Dependencies

pip install pygame-ce pygame_gui

### 4. Run the Game

python.exe main\main.py