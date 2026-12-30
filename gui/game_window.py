import tkinter as tk

from game.TheGame import Game

symbols = ['🐕', '🐈', '🐄', '🐟', '🐒', '🦁']


class GameWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Match Game")
        self.root.geometry("700x600")      
        self.start_new_game()
        self.update_timer()     

    def start_new_game(self):
        self.game = Game(symbols)
        self.buttons = []
        self.pending = None         

        self.game_frame = tk.Frame(self.root)
        self.game_frame.pack(expand=True)
        self.result_frame = None

        self.attempts_label = tk.Label(self.game_frame, text="Attempts: 0",
                                       font=("Arial", 16))
        self.attempts_label.pack(pady=5)
        self.time_label = tk.Label(self.game_frame, text="Time: 00:00:00",
                                   font=("Arial", 16))
        self.time_label.pack(pady=5)
        tk.Button(self.game_frame, text="Restart", font=("Arial", 14),
                  command=self.restart).pack(pady=5)
        self.create_board()

    def create_board(self):
        board_frame = tk.Frame(self.game_frame)
        board_frame.pack()

        for index in range(len(self.game.board.cards)):
            button = tk.Button(board_frame, text="?", width=4, height=2,
                               font=("Segoe UI Emoji", 28),
                               command=lambda i=index: self.on_card_click(i))
            button.grid(row=index // 4, column=index % 4, padx=5, pady=5)
            self.buttons.append(button)

    def on_card_click(self, index):
        result = self.game.select_card(index)
        self.update_board()

        if result == "mismatch":
            self.pending = self.root.after(1000, self.hide_cards)
        elif result == "matched" and self.game.is_complete():
            self.pending = self.root.after(500, self.show_completion)

    def hide_cards(self):
        self.game.hide_mismatch()
        self.update_board()

    def update_board(self):
        for index, button in enumerate(self.buttons):
            card = self.game.board.get_card(index)
            if card.state == "hidden":
                button.config(text="?", fg="black")
            else:
                button.config(text=card.value)
        self.attempts_label.config(text=f"Attempts: {self.game.attempts}")

    def format_time(self):
        minutes, seconds = divmod(int(self.game.elapsed_time()), 60)
        hours, minutes = divmod(minutes, 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    def update_timer(self):
        self.time_label.config(text=f"Time: {self.format_time()}")
        self.root.after(200, self.update_timer)

    def show_completion(self):
        self.game_frame.pack_forget()
        self.result_frame = tk.Frame(self.root)
        self.result_frame.pack(expand=True)

        tk.Label(self.result_frame, text="Well done!",
                 font=("Arial", 32)).pack(pady=20)
        tk.Label(self.result_frame, text=f"Attempts: {self.game.attempts}",
                 font=("Arial", 20)).pack(pady=5)
        tk.Label(self.result_frame, text=f"Time: {self.format_time()}",
                 font=("Arial", 20)).pack(pady=5)
        tk.Button(self.result_frame, text="Play again", font=("Arial", 16),
                  command=self.restart).pack(pady=20)

    def restart(self):
        if self.pending is not None:
            self.root.after_cancel(self.pending)
        self.game_frame.destroy()
        if self.result_frame is not None:
            self.result_frame.destroy()
        self.start_new_game()