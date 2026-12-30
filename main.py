import tkinter as tk
from gui.game_window import GameWindow

root = tk.Tk()
root.title("Memory Match Game")
GameWindow(root)
root.mainloop()