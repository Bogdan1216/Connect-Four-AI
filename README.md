# Connect Four AI

A terminal version of Connect Four in Python that I built during my first semester of Computer Science at Babeș-Bolyai University (UBB FMI). You can play against another person or against an AI opponent.

## Features

- Two modes: player vs. player and player vs. AI.
- Three difficulty levels for the AI (Easy, Medium, Hard), which use search depths of 2, 4 and 6.
- Win detection on rows, columns and both diagonals, plus draw detection when the board is full.
- Input validation: non-numeric input, columns outside 1-7 and full columns are rejected and the player is asked again.
- Unit tests for the game rules and for the AI.

## How the AI works

The AI uses **minimax with alpha-beta pruning**. It looks several moves ahead, assumes the opponent always plays their best reply, and cuts the branches that cannot change the final choice.

- When it reaches the depth limit (or the game ends), it scores the board with a heuristic that looks at every group of four cells and rewards or penalizes it depending on how many tokens each player has there. Central columns get extra value, because they take part in more possible lines.
- Moves are tried starting from the centre columns and moving outwards. Good moves are usually found early this way, so alpha-beta pruning cuts more branches.
- The human player moves first and the AI plays second.

## Project structure

```
src/
├── domain/     board.py   - the 6x7 board, stored as a NumPy array
├── services/   game.py    - game rules (turns, valid moves, win and draw checks)
│               ai.py      - minimax with alpha-beta pruning and the heuristic
├── ui/         ui.py      - menus and game loop in the terminal
├── tests/      tests.py   - unit tests
└── start.py               - entry point
```

## Run locally

You need Python 3 and NumPy. From the root of the repository:

```bash
python -m pip install numpy
python -m src.start
```

Columns are numbered 1-7 from left to right. Red and yellow circles are the two players and the white circle is an empty cell.
