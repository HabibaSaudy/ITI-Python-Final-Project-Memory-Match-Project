import os
import random
import time
from pathlib import Path

from game.Difficulty import Difficulties
from game.Player import validate_name
from game.TheGame import Game
from leaderboard.Leaderboard import rank_results
from leaderboard.storing_data import load_results, save_result

RESULTS_FILE = Path(__file__).parent / "results.json"
SYMBOLS = ['🐕', '🐈', '🐄', '🐟', '🐒', '🦁', '🐻', '🐴', '🐑', '🐔', '🐐', '🐇']


def show_board(game, message=""):
    os.system("cls" if os.name == "nt" else "clear")
    for i, card in enumerate(game.board.cards):
        text = f"[{i + 1}]" if card.state == "hidden" else card.value
        print(f"{text:^6}", end="")
        if (i + 1) % game.difficulty["columns"] == 0:
            print()
    print(f"\nScore: {game.score}  Attempts: {game.attempts}")
    print(message)


def ask_name():
    while True:
        name = input("Your name: ")
        error = validate_name(name)
        if error is None:
            return name.strip()
        print(error)


def ask_difficulty():
    while True:
        level = input("Easy, Medium or Hard: ").strip().title()
        if level in Difficulties:
            return level
        print("Unknown difficulty.")


def main():
    name, level = ask_name(), ask_difficulty()
    game = Game(random.sample(SYMBOLS, len(SYMBOLS)), level)
    total, message = len(game.board.cards), ""

    while not game.is_complete():
        show_board(game, message)
        choice = input(f"Card (1-{total}) or q: ").strip().lower()
        if choice == "q":
            return
        if choice not in [str(n) for n in range(1, total + 1)]:
            message = f"Enter a number from 1 to {total}."
            continue
        result = game.select_card(int(choice) - 1)
        message = "That card is already open." if result == "ignored" else ""
        if result == "mismatch":
            show_board(game, "No match.")
            time.sleep(2)
            game.hide_mismatch()

    seconds = int(game.elapsed_time())
    show_board(game, f"Well done, {name}! Time: {seconds} s")
    try:
        save_result(RESULTS_FILE, {
            "Player Name": name, "Difficulty": level, "Score": game.score,
            "Time": seconds, "Attempts": game.attempts})
        ranked = rank_results(load_results(RESULTS_FILE), level)
        for rank, r in enumerate(ranked[:5], start=1):
            print(f"{rank}. {r['Player Name']}  {r['Score']}")
    except (OSError, ValueError):
        print("Could not save or read the results.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")