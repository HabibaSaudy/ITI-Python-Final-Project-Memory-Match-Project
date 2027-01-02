"""Implement the game completion screen and result persistence."""

from gui.configuration import ACCENT, RESULTS_FILE, TITLE_FONT
from leaderboard.storing_data import save_result

class Results:
    """Manage game completion, result display, and score saving."""

    def show_completion(self):
        """Display the completed game statistics and available actions."""

        self.clear_screen()
        self.result_frame = self.frame(self.root)
        self.result_frame.pack(expand=True)

        # Information
        self.label(self.result_frame, "Well done!", size=36, color=ACCENT,
                   bold=True, family=TITLE_FONT).pack(pady=(0, 20))
        self.label(self.result_frame, f"Name: {self.player_name}",
                   size=18).pack(pady=3)
        self.label(self.result_frame, f"Difficulty: {self.game.level}",
                   size=18).pack(pady=3)

        # Statistics
        self.label(self.result_frame, f"Attempts: {self.game.attempts}",
                   size=18).pack(pady=3)
        self.label(self.result_frame,
                   f"Time: {self.format_time(self.game.elapsed_time())}",
                   size=18).pack(pady=3)
        self.label(self.result_frame, f"Score: {self.game.score}",
                   size=24, color=ACCENT, bold=True).pack(pady=(8, 18))

        # Controls
        self.button(self.result_frame, "Play again", self.start_new_game,
                    main=True, width=20).pack(pady=4)
        self.button(self.result_frame, "Return to main menu", self.show_menu,
                    width=20).pack(pady=4)
        self.button(self.result_frame, "View Leaderboard",
                    lambda: self.show_leaderboard(self.show_completion),
                    width=20).pack(pady=4)
        self.button(self.result_frame, "Exit", self.root.destroy,
                    width=20).pack(pady=4)

    def save_result_json(self):
        """Save the current player's game results to the JSON file."""

        save_result(RESULTS_FILE,
                    {"Player Name": self.player_name,
                     "Difficulty": self.game.level,
                     "Score": self.game.score,
                     "Time": int(self.game.elapsed_time()),
                     "Attempts": self.game.attempts
                     })

    def finish_game(self):
        """Save the completed game result and display the results screen."""

        self.save_result_json()
        self.show_completion()
