"""Implement the main menu and player setup screens."""

import tkinter as tk

from game.difficulty import DIFFICULTIES
from game.player import validate_name
from gui.configuration import (ACCENT, BG, ERROR, FONT, INK, MUTED, PANEL, PLAIN,
                        TEXT, TITLE_FONT)


class Menu:
    """Manage the main menu and new game setup interface."""

    def show_menu(self):
        """Display the main menu and its navigation controls."""

        self.clear_screen()
        menu = self.frame(self.root)
        menu.pack(expand=True)

        self.label(menu, "Welcome!", size=18, color=MUTED).pack()
        self.label(menu, "Memory Match Game", size=36, bold=True,
                   family=TITLE_FONT).pack(pady=(10, 40))

        # Controls
        self.button(menu, "Start New Game", self.show_setup,
                    main=True, size=15, width=20).pack(pady=8)
        self.button(menu, "View Leaderboard",
                    lambda: self.show_leaderboard(self.show_menu),
                    size=15, width=20).pack(pady=8)
        self.button(menu, "Exit", self.root.destroy,
                    size=15, width=20).pack(pady=8)

    def show_setup(self):
        """Display player information and difficulty selection."""

        self.clear_screen()
        setup = self.frame(self.root)
        setup.pack(expand=True)

        # Player Information
        self.label(setup, "Your name", size=18, bold=True).pack(pady=(0, 8))
        self.name_entry = tk.Entry(setup, font=(FONT, 16), width=22,
                                   justify="center", relief="flat",
                                   bg=TEXT, fg=INK, insertbackground=INK,
                                   highlightthickness=3,
                                   highlightbackground=PLAIN,
                                   highlightcolor=ACCENT)
        self.name_entry.insert(0, self.player_name)
        self.name_entry.pack(pady=5, ipady=6)
        self.error_label = self.label(setup, "", size=11, color=ERROR)
        self.error_label.pack(pady=(0, 10))

        # Difficulty Levels
        for level in DIFFICULTIES.keys():
            tk.Radiobutton(setup, text=level, value=level,
                           variable=self.difficulty_choice,
                           font=(FONT, 14), bg=BG, fg=TEXT,
                           activebackground=BG, activeforeground=ACCENT,
                           selectcolor=PANEL, highlightthickness=0,
                           cursor="hand2").pack(pady=2)

        # Controls
        self.button(setup, "Start Game", self.on_start,
                    main=True, size=14).pack(side="left", pady=25)
        self.button(setup, "Back", self.show_menu,
                    size=14).pack(side="right", pady=25)

    def on_start(self):
        """Validate player information and start a new game."""
                
        name = self.name_entry.get()
        error = validate_name(name)

        if error is None:
            self.player_name = name.strip()
            self.start_new_game()
        else:
            self.error_label.config(text=error)
            return