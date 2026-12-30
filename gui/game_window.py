import tkinter as tk

from game.TheGame import Game

symbols = ['🐕', '🐈', '🐄', '🐟', '🐒', '🦁', '🐻', '🐴', '🐑', '🐔', '🐐', '🐇']


class GameWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Match Game")
        self.root.geometry("800x700")      
        self.root.resizable(False, False)

        self.start_new_game()
        self.update_timer()     

    def start_new_game(self):
        self.game = Game(symbols, difficulty="Hard")
        self.buttons = []
        self.pending = None         

        self.game_frame = tk.Frame(self.root)
        self.game_frame.pack(expand=True, fill="both")
        self.result_frame = None

        top = tk.Frame(self.game_frame)
        top.pack(fill="x", padx=15, pady=10)     

        left = tk.Frame(top)
        left.pack(side="left")
        right = tk.Frame(top)
        right.pack(side="right")
        font = ("Arial", 13)
  
        # Statistics
        self.attempts_label = tk.Label(left, text="Attempts: 0", font=font)
        self.matched_label = tk.Label(left, text="Matched Pairs: 0", font=font)
        self.unmatched_label = tk.Label(left, text=f"Remaining Pairs: {self.game.calculate_pairs()}", font=font)
        for label in (self.attempts_label, self.matched_label, self.unmatched_label):
            label.pack(anchor="w")               # align to the left

        self.time_label = tk.Label(right, text="Time: 00:00:00", font=font)
        self.score_label = tk.Label(right, text="Score: 0", font=font)
        for label in (self.time_label, self.score_label):
            label.pack(anchor="e")               # align to the right

        # Controls
        controls = tk.Frame(self.game_frame)
        controls.pack(side="bottom", pady=50)

        tk.Button(controls, text="Return to main menu", font=("Arial", 14),
                  command=self.restart).pack(side="left", padx=5) ######## Need adjusing later
        tk.Button(controls, text="Restart", font=("Arial", 14),
                  command=self.restart).pack(side="right", padx=5)
        
        self.create_board()

    def create_board(self):
        board_frame = tk.Frame(self.game_frame)
        board_frame.pack(expand=True, pady=5)

        for index in range(len(self.game.board.cards)):
            button = tk.Button(board_frame, text="?", width=5, height=2,
                               font=("Segoe UI Emoji", 22),
                               command=lambda i=index: self.on_card_click(i))
            columns = self.game.difficulty["columns"]
            button.grid(row=index // columns, column=index % columns, padx=4, pady=4)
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
        self.score_label.config(text=f"Score: {self.game.score}")
        self.matched_label.config(text=f"Matched Pairs: {self.game.matched}")
        self.unmatched_label.config(text=f"Remaining Pairs: {(len(self.game.board.cards) // 2) - (self.game.matched)}")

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

        # Information
        tk.Label(self.result_frame, text="Well done!",
                 font=("Arial", 32)).pack(pady=20)
        tk.Label(self.result_frame, text="Name: Habiba",
                 font=("Arial", 20)).pack(pady=5)          ### Name as input later
        tk.Label(self.result_frame, text=f"Difficulty: {self.game.level}",
                 font=("Arial", 20)).pack(pady=5)           
        
        # Statistcs
        tk.Label(self.result_frame, text=f"Attempts: {self.game.attempts}",
                 font=("Arial", 20)).pack(pady=5)
        tk.Label(self.result_frame, text=f"Time: {self.format_time()}",
                 font=("Arial", 20)).pack(pady=5)
        tk.Label(self.result_frame, text=f"Score: {self.game.score}",
                 font=("Arial", 20)).pack(pady=5)

        # Controls
        tk.Button(self.result_frame, text="Return to main menu", font=("Arial", 16),
                  command=self.restart).pack(pady=5) ######## Need adjusing later
        tk.Button(self.result_frame, text="Play again", font=("Arial", 16),
                  command=self.restart).pack(pady=5)
        tk.Button(self.result_frame, text="Exit", font=("Arial", 16),
                  command=self.root.destroy).pack(pady=5)

    def restart(self):
        if self.pending is not None:
            self.root.after_cancel(self.pending)
        self.game_frame.destroy()
        if self.result_frame is not None:
            self.result_frame.destroy()
        self.start_new_game()