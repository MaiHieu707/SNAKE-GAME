# SNAKE GAME

A classic **Snake** game built with Python and Pygame — a practice project covering the game loop, state machines, event handling, and collision detection. Pick a difficulty, steer the snake with the keyboard, eat apples to grow, and avoid the walls and your own tail.

## Features

- **Difficulty menu** — click EASY, MEDIUM, or HARD before the game starts
  - EASY: snake moves every 3 seconds · MEDIUM: every 1.5 s · HARD: every 0.5 s
- **Snake movement** — arrow keys or WASD; the snake can't reverse into itself
- **Apples** — spawn at random free cells; eating one raises the score and grows the snake
- **Lose conditions** — hitting the border or colliding with the body ends the game
- **Game over screen** — shows the final score with a RESTART button (click) or Enter key
- **Checkerboard grass** — alternating light/dark green tiles drawn per cell

## How It Works

```
game_state machine
 ├── "difficulty"  — mouse-click menu, sets LEVEL and switches to playing
 ├── "playing"     — main game loop
 └── "game_over"   — restart via click or Enter
```

| Component | Responsibility |
|---|---|
| `DRAW_GRASS()` | Draws the 25×25 checkerboard grid |
| `spawn_apple()` | Picks a random cell not occupied by the head or body |
| `RESET()` | Restores initial state (head, body, direction, apple, score) for a new game |
| Main loop | Processes events, updates the move timer, moves the snake, checks collisions, renders everything |

The snake moves on a timer rather than every frame: `move_timer` accumulates `1/FPS` each frame and only advances the snake when it reaches `move_delay` — so the same game loop supports all three speeds. Movement input is filtered so the snake can never turn 180° into itself.

## Architecture

Flow of the state machine and one move tick — from the difficulty menu through movement, collision checks, and eating:

![Game flow diagram](docs/game-flow.svg)

## Getting Started

### Prerequisites
- Python 3 with Pygame

```bash
pip install pygame
```

### Run

```bash
python SNAKE.py
```

## Controls

| Input | Action |
|---|---|
| Arrow keys / WASD | Steer the snake |
| Mouse click | Pick difficulty · press RESTART |
| Enter | Restart from the game-over screen |

## Project Structure

```
SNAKE-GAME/
└── SNAKE.py   # full source (single file)
```

## License

This project is licensed under the [MIT License](LICENSE).
