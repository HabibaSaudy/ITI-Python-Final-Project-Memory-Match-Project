"""Initialize the main application window and manage screen navigation."""

import tkinter as tk

from gui.configuration import BG
from gui.game_screen import GameScreen
from gui.leaderboard_screen import Leaderboard
from gui.menu_screen import Menu
from gui.results_screen import Results
from gui.theme import Style


class GameWindow(Style, Menu, GameScreen,
                 Results, Leaderboard):
    """Represent the main Tkinter application window."""    
    
    def __init__(self, root):
        """Initialize the application window and its initial state.

        Args:
            root (tk.Tk): Main Tkinter application window.
        """        
        self.root = root
        self.root.title("Memory Match Game")
        self.root.geometry("800x700")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)
        self.setup_styles()

        self.pending = None
        self.timer_id = None

        self.player_name = ""
        self.difficulty_choice = tk.StringVar(value="Easy")

        self.show_menu()

    def clear_screen(self):
        """Cancel pending callbacks and remove existing widgets."""        
        if self.pending is not None:
            self.root.after_cancel(self.pending)
            self.pending = None
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        for widget in self.root.winfo_children():
            widget.destroy()

    def format_time(self, total):
        """Format elapsed seconds as HH:MM:SS.

        Args:
            total (float): Elapsed time in seconds.

        Returns:
            str: Formatted time string.
        """        
        minutes, seconds = divmod(int(total), 60)
        hours, minutes = divmod(minutes, 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"