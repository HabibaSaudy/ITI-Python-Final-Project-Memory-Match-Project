"""Implement the gameplay screen and synchronize the board display."""

import tkinter as tk

from game.the_game import Game
from gui.configuration import (ACCENT, ACCENT_HOVER, INK, MATCHED, PANEL, TEXT,
                        symbols)

class GameScreen:
    """Manage the game screen, card buttons, and game statistics."""    
    
    def create_board(self):
        """Create and arrange the card buttons on the game board."""        
        board_frame = self.frame(self.game_frame)
        board_frame.pack(expand=True, pady=5)

        for index in range(len(self.game.board.cards)):
            button = tk.Button(board_frame, text="?", width=5, height=2,
                               font=("Segoe UI Emoji", 22),
                               bg=ACCENT, fg=INK,
                               activebackground=ACCENT_HOVER,
                               relief="flat", bd=0, cursor="hand2",
                               command=lambda i=index: self.on_card_click(i))
            columns = self.game.difficulty["columns"]
            button.grid(row=index // columns, column=index % columns, padx=5, pady=5)
            self.buttons.append(button)

    def update_timer(self):
        """Refresh the displayed game timer periodically."""        
        self.time_label.config(text=f"Time: {self.format_time(self.game.elapsed_time())}")
        self.timer_id = self.root.after(200, self.update_timer)

    def start_new_game(self):
        """Initialize a new game and display its interface."""        
        self.clear_screen()
        self.game = Game(symbols, self.difficulty_choice.get())
        self.buttons = []

        self.game_frame = self.frame(self.root)
        self.game_frame.pack(expand=True, fill="both")

        top = self.frame(self.game_frame, PANEL)
        top.pack(fill="x")

        left = self.frame(top, PANEL)
        left.pack(side="left", padx=20, pady=10)
        right = self.frame(top, PANEL)
        right.pack(side="right", padx=20, pady=10)

        # Statistics
        self.attempts_label = self.label(left, "Attempts: 0", size=12)
        self.matched_label = self.label(left, "Matched Pairs: 0", size=12)
        self.unmatched_label = self.label(
            left, f"Remaining Pairs: {self.game.calculate_pairs()}", size=12)
        for label in (self.attempts_label, self.matched_label, self.unmatched_label):
            label.pack(anchor="w")

        self.time_label = self.label(right, "Time: 00:00:00", size=14, bold=True)
        self.score_label = self.label(right, "Score: 0", size=18,
                                      color=ACCENT, bold=True)
        for label in (self.time_label, self.score_label):
            label.pack(anchor="e")

        # Controls
        controls = self.frame(self.game_frame)
        controls.pack(side="bottom", pady=25)

        self.button(controls, "Return to main menu",
                    self.show_menu).pack(side="left", padx=8)
        self.button(controls, "Restart",
                    self.start_new_game).pack(side="right", padx=8)

        self.create_board()
        self.update_timer()

    def on_card_click(self, index):
        """Handle a player's click on a card.

        Args:
            index (int): Index of the selected card.
        """        
        result = self.game.select_card(index)
        self.update_board()

        if result == "mismatch":
            self.pending = self.root.after(1000, self.hide_cards)
        elif result == "matched" and self.game.is_complete():
            self.pending = self.root.after(500, self.finish_game)

    def hide_cards(self):
        """Hide mismatched cards and refresh the board display."""        
        self.game.hide_mismatch()
        self.update_board()

    def update_board(self):
        """Synchronize card buttons and statistics with game state."""        
        for index, button in enumerate(self.buttons):
            card = self.game.board.get_card(index)
            if card.state == "hidden":
                button.config(text="?", fg=INK, bg=ACCENT,
                              activebackground=ACCENT_HOVER)
            else:
                color = MATCHED if card.state == "matched" else TEXT
                button.config(text=card.value, fg=INK, bg=color,
                              activebackground=color)
        self.attempts_label.config(text=f"Attempts: {self.game.attempts}")
        self.score_label.config(text=f"Score: {self.game.score}")
        self.matched_label.config(text=f"Matched Pairs: {self.game.matched}")
        self.unmatched_label.config(text=f"Remaining Pairs: {(len(self.game.board.cards) // 2) - (self.game.matched)}")
