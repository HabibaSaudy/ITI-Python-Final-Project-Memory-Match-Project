"""Configure the visual styles of the application's Tkinter widgets."""

import tkinter as tk
from tkinter import ttk

from gui.configuration import (ACCENT, ACCENT_HOVER, BG, FONT, INK, MATCHED,
                        PANEL, PLAIN, PLAIN_HOVER, TEXT)

class Style:
    """Provide reusable widget styling and creation methods."""

    def setup_styles(self):
        """Configure the styles used by ttk widgets."""

        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PLAIN, foreground=TEXT,
                        font=(FONT, 11, "bold"), padding=(22, 8), borderwidth=0)
        style.map("TNotebook.Tab",
                  background=[("selected", ACCENT)],
                  foreground=[("selected", INK)])
        style.configure("Treeview", background=TEXT, fieldbackground=TEXT,
                        foreground=INK, rowheight=32, font=(FONT, 11),
                        borderwidth=0)
        style.configure("Treeview.Heading", background=PANEL, foreground=TEXT,
                        font=(FONT, 11, "bold"), padding=8, relief="flat")
        style.map("Treeview.Heading", background=[("active", PANEL)])
        style.map("Treeview", background=[("selected", MATCHED)],
                  foreground=[("selected", INK)])

    def label(self, parent, text, size=14, color=TEXT, bold=False, family=FONT):
        """Create and return a styled Tkinter label."""

        font = (family, size, "bold") if bold else (family, size)
        return tk.Label(parent, text=text, font=font, fg=color,
                        bg=parent.cget("bg"))

    def button(self, parent, text, command, main=False, size=13, width=0):
        """Create and return a styled Tkinter button."""

        normal = ACCENT if main else PLAIN
        hover = ACCENT_HOVER if main else PLAIN_HOVER
        color = INK if main else TEXT
        widget = tk.Button(parent, text=text, command=command, width=width,
                           font=(FONT, size, "bold"), bg=normal, fg=color,
                           activebackground=hover, activeforeground=color,
                           relief="flat", bd=0, padx=18, pady=6,
                           cursor="hand2")
        widget.bind("<Enter>", lambda event: widget.config(bg=hover))
        widget.bind("<Leave>", lambda event: widget.config(bg=normal))
        return widget

    def frame(self, parent, color=BG):
        """Create and return a Tkinter frame with a background color."""

        return tk.Frame(parent, bg=color)