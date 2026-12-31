# Memory Match Game

A single-player card-matching game built with Python, OOP and Tkinter as an ITI final project.

## Features

- Main menu: new game, leaderboard, exit
- Player name with validation
- Three difficulty levels
- Animal emoji theme, shuffled for every game
- Live attempts, matched pairs, remaining pairs, time and score
- Results screen, restart and play again
- Leaderboard saved to JSON, with a tab for ranking by score for each difficulty

| Difficulty | Board | Cards | Pairs | Multiplier |
|---|---|---|---|---|
| Easy | 3 x 4 | 12 | 6 | 1 |
| Medium | 4 x 4 | 16 | 8 | 2 |
| Hard | 4 x 6 | 24 | 12 | 3 |

## Installation

1. Install [Python 3](https://www.python.org/downloads/). Tkinter is included with the standard Windows installer. On Ubuntu or Debian, install it with `sudo apt install python3-tk`.
2. Download the project:

```
git clone https://github.com/HabibaSaudy/ITI-Python-Final-Project-Memory-Match-Project.git
cd ITI-Python-Final-Project-Memory-Match-Project
```

No other packages are needed.

## Running the application

From the project folder:

```
python main.py
```

## How to play

1. Choose **Start New Game**, enter your name and pick a difficulty.
2. Click two cards. Matching cards stay open; others hide after 1 second.
3. Find all the pairs to finish. The timer starts on your first click.

A name must have 2 to 15 characters, start with a letter and contain only letters, digits and spaces.

## Scoring

**score = max(0, M x (100 x matched pairs - 10 x mismatches) - seconds)**

- **M** is the difficulty multiplier.
- The score starts at 0 and updates after every attempt, so players see the effect of each decision without a distracting countdown.
- The time penalty is 1 point per second and is not multiplied.
- The score is never negative. It is final when the last pair is matched.

| Game | Pairs | Mismatches | Time (s) | Score |
|---|---|---|---|---|
| Easy, perfect memory | 6 | 0 | 20 | 580 |
| Easy, average | 6 | 3 | 40 | 530 |
| Easy, weak | 6 | 10 | 90 | 410 |
| Medium | 8 | 5 | 70 | 1430 |
| Hard | 12 | 12 | 180 | 3060 |
| Very weak Easy | 6 | 30 | 400 | 0 |

Fewer mistakes and less time always give an equal or higher score.

## Leaderboard

Only completed games are saved, in `results.json`. Each difficulty is ranked separately:

1. Higher score
2. Then faster time
3. Then fewer attempts

If all three are equal, the result saved first ranks higher.

## Project structure

| Path | Contents |
|---|---|
| `main.py` | Starts the game |
| `game/` | Cards, board, rules, difficulty and name validation |
| `leaderboard/` | Saving, loading and ranking results |
| `gui/` | Tkinter screens |
| `tests/` | Unit tests |

The `game/` and `leaderboard/` packages do not depend on Tkinter, so they can be tested without opening a window.

## Testing

```
python -m unittest -v
```