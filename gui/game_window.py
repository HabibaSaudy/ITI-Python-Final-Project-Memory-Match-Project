import tkinter as tk
from tkinter import ttk
from pathlib import Path

from game.Player import validate_name
from leaderboard.storing_data import load_results, save_result
from leaderboard.Leaderboard import rank_results
from game.Difficulty import Difficulties
from game.TheGame import Game

RESULTS_FILE = Path(__file__).parent.parent / "results.json"

symbols = ['🐕', '🐈', '🐄', '🐟', '🐒', '🦁', '🐻', '🐴', '🐑', '🐔', '🐐', '🐇']


class GameWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Match Game")
        self.root.geometry("800x700")      
        self.root.resizable(False, False)

        self.pending = None
        self.timer_id = None

        self.player_name = ""
        self.difficulty_choice = tk.StringVar(value="Easy")

        self.show_menu()

    def clear_screen(self):
        if self.pending is not None:
            self.root.after_cancel(self.pending)
            self.pending = None
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        for widget in self.root.winfo_children(): 
            widget.destroy()

    def show_menu(self):
        self.clear_screen()
        menu = tk.Frame(self.root)
        menu.pack(expand=True)          

        tk.Label(menu, text="Welcome!", font=("Arial", 20)).pack()
        tk.Label(menu, text="Memory Match Game",
                 font=("Arial", 32, "bold")).pack(pady=20)

        # Controls
        tk.Button(menu, text="Start New Game", font=("Arial", 16), width=18,
                      command=self.show_setup).pack(pady=8)
        tk.Button(menu, text="View Leaderboard", font=("Arial", 16), width=18,
                      command=lambda: self.show_leaderboard(self.show_menu)).pack(pady=8) 
        tk.Button(menu, text="Exit", font=("Arial", 16), width=18,
                      command=self.root.destroy).pack(pady=8)

    def show_setup(self):
        self.clear_screen()
        setup = tk.Frame(self.root)
        setup.pack(expand=True)

        # Player Information
        tk.Label(setup, text="Your name", font=("Arial", 16)).pack()
        self.name_entry = tk.Entry(setup, font=("Arial", 16))
        self.name_entry.insert(0, self.player_name)
        self.name_entry.pack(pady=5)
        self.error_label = tk.Label(setup, text="", fg="red")
        self.error_label.pack()

        # Difficulty Levels
        for level in Difficulties.keys():
            tk.Radiobutton(setup, text=level, value=level,
                           variable=self.difficulty_choice,
                           font=("Arial", 14)).pack()

        # Controls
        tk.Button(setup, text="Start Game", font=("Arial", 16),
                          command=self.on_start).pack(side="left", pady=10)
        
        tk.Button(setup, text="Back", font=("Arial", 16),
                          command=self.show_menu).pack(side="right", pady=10)

    def on_start(self):
        name = self.name_entry.get()
        error = validate_name(name)

        if error is None:
            self.player_name = name.strip()
            self.start_new_game()
        else:
            self.error_label.config(text=error)
            return
    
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

    def format_time(self, total):
        minutes, seconds = divmod(int(total), 60)
        hours, minutes = divmod(minutes, 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    def update_timer(self):
        self.time_label.config(text=f"Time: {self.format_time(self.game.elapsed_time())}")
        self.timer_id = self.root.after(200, self.update_timer)

    def start_new_game(self):
        self.clear_screen()
        self.game = Game(symbols, self.difficulty_choice.get())
        self.buttons = []       

        self.game_frame = tk.Frame(self.root)
        self.game_frame.pack(expand=True, fill="both")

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
            label.pack(anchor="w")             

        self.time_label = tk.Label(right, text="Time: 00:00:00", font=font)
        self.score_label = tk.Label(right, text="Score: 0", font=font)
        for label in (self.time_label, self.score_label):
            label.pack(anchor="e")               

        # Controls
        controls = tk.Frame(self.game_frame)
        controls.pack(side="bottom", pady=50)

        tk.Button(controls, text="Return to main menu", font=("Arial", 14),
                  command=self.show_menu).pack(side="left", padx=5)
        tk.Button(controls, text="Restart", font=("Arial", 14),
                  command=self.start_new_game).pack(side="right", padx=5)
        
        self.create_board()
        self.update_timer()

    def on_card_click(self, index):
        result = self.game.select_card(index)
        self.update_board()

        if result == "mismatch":
            self.pending = self.root.after(1000, self.hide_cards)
        elif result == "matched" and self.game.is_complete():
            self.pending = self.root.after(500, self.finish_game)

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

    def show_completion(self):
        self.clear_screen()
        self.result_frame = tk.Frame(self.root)
        self.result_frame.pack(expand=True)

        # Information
        tk.Label(self.result_frame, text="Well done!",
                 font=("Arial", 32)).pack(pady=20)
        tk.Label(self.result_frame, text=f"Name: {self.player_name}",
                 font=("Arial", 20)).pack(pady=5)     
        tk.Label(self.result_frame, text=f"Difficulty: {self.game.level}",
                 font=("Arial", 20)).pack(pady=5)           
        
        # Statistcs
        tk.Label(self.result_frame, text=f"Attempts: {self.game.attempts}",
                 font=("Arial", 20)).pack(pady=5)
        tk.Label(self.result_frame, text=f"Time: {self.format_time(self.game.elapsed_time())}",
                 font=("Arial", 20)).pack(pady=5)
        tk.Label(self.result_frame, text=f"Score: {self.game.score}",
                 font=("Arial", 20)).pack(pady=5)

        # Controls
        tk.Button(self.result_frame, text="Play again", font=("Arial", 16),
                  command=self.start_new_game).pack(pady=5)
        tk.Button(self.result_frame, text="Return to main menu", font=("Arial", 16),
                  command=self.show_menu).pack(pady=5) 
        tk.Button(self.result_frame, text="View Leaderboard", font=("Arial", 16), width=18,
                              command=lambda: self.show_leaderboard(self.show_completion)).pack(pady=8) 
        tk.Button(self.result_frame, text="Exit", font=("Arial", 16),
                  command=self.root.destroy).pack(pady=5)

    def save_result_json(self):
        save_result(RESULTS_FILE,
                    {"Player Name": self.player_name,
                   "Difficulty": self.game.level,
                   "Score": self.game.score,
                   "Time": int(self.game.elapsed_time()),
                   "Attempts": self.game.attempts
                   })

    def finish_game(self):
        self.save_result_json()
        self.show_completion()

    def create_table(self, parent, ranked):
        columns = ("Rank", "Name", "Score", "Time", "Attempts")
        table = ttk.Treeview(parent, columns=columns, show="headings")

        for column in columns:
            table.heading(column, text=column)
            table.column(column, width=120, anchor="center")

        for rank, r in enumerate(ranked, start=1):
            table.insert("", "end", values=(
                rank, r["Player Name"], r["Score"],
                self.format_time(r["Time"]), r["Attempts"]))

        table.pack(expand=True, fill="both")

    def show_leaderboard(self, go_back):       
        self.clear_screen()
        
        tk.Label(self.root, text="Leaderboard",
                 font=("Arial", 20)).pack(pady=40)

        # Controls
        tk.Button(self.root, text="Back", command=go_back).pack(side="bottom", pady=15)

        # Leaderboard Table
        notebook = ttk.Notebook(self.root)
        notebook.pack(expand=True, fill="both", padx=20)

        results = load_results(RESULTS_FILE)

        for level in Difficulties:              # one tab per difficulty
            tab = tk.Frame(notebook)
            notebook.add(tab, text=level)
            self.create_table(tab, rank_results(results, level))