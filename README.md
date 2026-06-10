# Tic-Tac-Toe AI

A two-file Tic-Tac-Toe game with a graphical interface and an unbeatable AI opponent powered by the Minimax algorithm.

## Features

- Play as **X** or **O** — you always go first as X, or let the AI open as X
- Unbeatable AI that plays optimally in every situation
- Clean Pygame GUI with a 600×400 window
- "Play Again" button to restart without relaunching

## Requirements

- Python 3.x
- [Pygame](https://www.pygame.org/)
- `OpenSans-Regular.ttf` font file in the same directory

Install Pygame via pip:

```bash
pip install pygame
```

## Project Structure

```
.
├── runner.py         # Pygame GUI — rendering, input handling, game loop
├── tictactoe.py      # Game logic — board state, rules, Minimax AI
└── OpenSans-Regular.ttf
```

## How to Run

```bash
python runner.py
```

## How to Play

1. On launch, choose to play as **X** or **O**
2. Click any empty cell to place your move
3. The AI responds automatically after a brief pause
4. When the game ends, click **Play Again** to restart

## How the AI Works

The AI uses **Minimax**, a recursive decision-tree algorithm that evaluates every possible future board state and picks the move that guarantees the best outcome.

- If the AI is **X** (maximiser) — it seeks the move with the highest score
- If the AI is **O** (minimiser) — it seeks the move with the lowest score
- Scores: `+1` = X wins, `-1` = O wins, `0` = draw

Because Minimax explores the full game tree, the AI never makes a mistake. The best a human player can achieve against it is a draw.

## File Overview

### `tictactoe.py`

| Function | Description |
|---|---|
| `initial_state()` | Returns a fresh empty 3×3 board |
| `player(board)` | Returns whose turn it is (`X` or `O`) |
| `actions(board)` | Returns all valid `(i, j)` moves as a set |
| `result(board, action)` | Returns a new board after applying a move |
| `winner(board)` | Returns `X`, `O`, or `None` |
| `terminal(board)` | Returns `True` if the game is over |
| `utility(board)` | Returns `1`, `-1`, or `0` for terminal boards |
| `minimax(board)` | Returns the optimal move for the current player |

### `runner.py`

Handles the full Pygame loop: drawing the board, rendering X/O pieces, detecting mouse clicks, triggering AI moves, and showing game-over state.
