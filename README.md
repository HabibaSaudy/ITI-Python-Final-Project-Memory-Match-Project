# Memory Match Game

A single-player card-matching game developed using **Python, Object-Oriented Programming (OOP), and Tkinter** as an ITI Python Programming Final Project.

The objective is to find all matching pairs of cards in the shortest possible time while minimizing mistakes. The game features three difficulty levels, a scoring system, and a persistent leaderboard.

## Features

- **Main Menu:** Start a new game, view the leaderboard, or exit.
- **Player Validation:** Enter a player name before starting a game.
- **Three Difficulty Levels:** Choose between Easy, Medium, and Hard.
- **Randomized Board:** Animal emoji cards are shuffled for every new game.
- **Live Game Statistics:** Track attempts, matched pairs, remaining pairs, elapsed time, and score.
- **Game Results:** View your final performance after completing the game.
- **Game Controls:** Restart, return to the main menu, or play again.
- **Persistent Leaderboard:** Completed games are saved in a JSON file and ranked separately for each difficulty.

### Difficulty Levels

| Difficulty | Board Size | Cards | Pairs | Multiplier |
|---|---:|---:|---:|---:|
| Easy | 3 × 4 | 12 | 6 | 1 |
| Medium | 4 × 4 | 16 | 8 | 2 |
| Hard | 4 × 6 | 24 | 12 | 3 |

## Preview
![Main Menu](screenshots/menu_screen.png)
![Setup Screen](screenshots/setup_screen.png)
![Game](screenshots/game_screen.png)
![Results](screenshots/results_screen.png)
![Leaderboard](screenshots/leaderboard_screen.png)


## Installation

### Prerequisites

- Python 3 installed.
- Tkinter (included with the standard Windows Python installer).

On Ubuntu or Debian, install Tkinter using:

```bash
sudo apt install python3-tk
```

### Clone the Repository

```bash
git clone https://github.com/HabibaSaudy/ITI-Python-Final-Project-Memory-Match-Project.git
cd ITI-Python-Final-Project-Memory-Match-Project
```

No additional Python packages are required.

## Running the Application

From the project root directory, run:

```bash
python main.py
```

## How to Play

1. Choose **Start New Game** from the main menu.
2. Enter your player name and select a difficulty level.
3. Click two cards to reveal them.
4. Matching cards remain visible. Non-matching cards are hidden again after one second.
5. Continue until all pairs have been matched.
6. View your final score and game statistics.

**Note:** The timer starts when you click your first card, not when the game screen opens.

### Player Name Validation

A valid player name must:
- Contain between 2 and 15 characters.
- Start with a letter.
- Contain only letters, digits, and spaces.

## Scoring System

The game uses the following formula:

$$
\text{Score} = \max(0,\ M \times (100P - 10W) - T)
$$

Where:

- **M:** Difficulty multiplier (Easy = 1, Medium = 2, Hard = 3).
- **P:** Number of matched pairs.
- **W:** Number of mismatched attempts.
- **T:** Elapsed time in seconds.

### Scoring Rules

- Each matched pair awards 100 points before applying the difficulty multiplier.
- Each mismatch deducts 10 points before applying the multiplier.
- One point is deducted for every elapsed second. The time penalty is not multiplied.
- The score cannot become negative.
- The score is updated after each attempt and finalized when all pairs are matched.

### Scoring Examples

| Game | Pairs | Mismatches | Time (s) | Final Score |
|---|---:|---:|---:|---:|
| Easy – Perfect Memory | 6 | 0 | 20 | 580 |
| Easy – Average | 6 | 3 | 40 | 530 |
| Easy – Weak | 6 | 10 | 90 | 410 |
| Medium | 8 | 5 | 70 | 1430 |
| Hard | 12 | 12 | 180 | 3060 |
| Easy – Very Weak | 6 | 30 | 400 | 0 |

The scoring system rewards accuracy and speed while ensuring that players always receive a non-negative score.

## Leaderboard

Completed game results are stored locally in `results.json`.

The leaderboard displays rankings separately for each difficulty level.

Results are sorted according to the following criteria:

1. Higher score ranks first.
2. If scores are equal, the faster completion time ranks higher.
3. If both score and time are equal, fewer attempts rank higher.
4. If all three are equal, the result saved first ranks higher.

Only completed games are recorded.

## Project Structure

The project is organized into separate packages to maintain modularity and separation of concerns.

| Path | Responsibility |
|---|---|
| `main.py` | Application entry point. |
| `game/` | Core game logic, including cards, board generation, game rules, difficulty settings, and player validation. |
| `gui/` | Tkinter interface, including the game window and application screens. |
| `leaderboard/` | Saving, loading, and ranking game results. |
| `tests/` | Unit tests for verifying application behavior. |

The core game logic and leaderboard functionality are separated from the GUI, allowing them to be tested independently without opening a Tkinter window.

## Testing

The project includes automated unit tests using Python's built-in `unittest` framework.

To run all tests from the project root directory:

```bash
python -m unittest -v
```

The tests cover game logic, card behavior, difficulty levels, scoring, and other application functionality.

## Technologies Used

- **Python:** Core programming language.
- **Tkinter:** Graphical user interface.
- **JSON:** Local storage for leaderboard results.
- **Unittest:** Automated testing.
- **Git & GitHub:** Version control and project hosting.

---

**Developed as an ITI Python Programming Final Project – AI & Machine Learning Track.**