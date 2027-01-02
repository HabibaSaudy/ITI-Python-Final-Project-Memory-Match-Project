"""Implement the leaderboard interface for different difficulty levels."""

from tkinter import ttk

from game.difficulty import DIFFICULTIES
from gui.configuration import RESULTS_FILE, TITLE_FONT
from leaderboard.leaderboard import rank_results
from leaderboard.storing_data import load_results

class Leaderboard:
    """Display ranked player results in a tabular interface."""

    def create_table(self, parent, ranked):
        """Create a leaderboard table using ranked player records.

        Args:
            parent: Tkinter container that holds the table.
            ranked (list): Ranked leaderboard records.
        """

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
        """Display leaderboard tabs for all difficulty levels.

        Args:
            go_back (callable): Function used to return to the previous screen.
        """

        self.clear_screen()

        self.label(self.root, "Leaderboard", size=28, bold=True,
                   family=TITLE_FONT).pack(pady=30)

        # Controls
        self.button(self.root, "Back", go_back,
                    width=12).pack(side="bottom", pady=20)

        # Leaderboard Table
        notebook = ttk.Notebook(self.root)
        notebook.pack(expand=True, fill="both", padx=30)

        results = load_results(RESULTS_FILE)

        for level in DIFFICULTIES:              # one tab per difficulty
            tab = self.frame(notebook)
            notebook.add(tab, text=level)
            self.create_table(tab, rank_results(results, level))