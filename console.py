import os
import time

from game.TheGame import Game

SYMBOLS = ['🐕', '🐈', '🐄', '🐟', '🐒', '🦁']


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")
    print("\033[2J\033[3J\033[H", end="", flush=True)


def show_board(game):
    print()
    for i, card in enumerate(game.board.cards):
        text = f"[{i + 1}]" if card.state == "hidden" else card.value
        print(f"{text:^6}", end="")
        if i % 4 == 3:
            print()
    print()


def main():
    game = Game(SYMBOLS)
    message = ""

    while not game.is_complete():
        clear_screen()
        show_board(game)
        print(message)
        message = ""

        choice = input("Pick a card (1-12) or q to quit: ").strip()

        if choice.lower() == "q":
            return
        if choice not in [str(n) for n in range(1, 13)]:
            message = "Please enter a number from 1 to 12."
            continue

        result = game.select_card(int(choice) - 1)

        if result == "ignored":
            message = "That card is already open."
        elif result == "mismatch":
            clear_screen()
            show_board(game)
            print("No match.")
            time.sleep(2)
            game.hide_mismatch()

    clear_screen()
    show_board(game)
    print(f"Well done! Attempts: {game.attempts}, "
          f"time: {int(game.elapsed_time())} s")


if __name__ == "__main__":
    main()