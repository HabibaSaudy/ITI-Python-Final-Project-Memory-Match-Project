"""Store shared application configuration and visual constants."""

from pathlib import Path

RESULTS_FILE = Path(__file__).parent.parent / "results.json"

symbols = ['🐕', '🐈', '🐄', '🐟', '🐒', '🦁', '🐻', '🐴', '🐑', '🐔', '🐐', '🐇']

# Appearance 
BG = "#12464a"        # table green
PANEL = "#0d373a"     # darker strip
TEXT = "#ffffff"
MUTED = "#b8d8d6"
INK = "#14292b"
ACCENT = "#f2b134"    # card backs and main buttons
ACCENT_HOVER = "#ffc654"
PLAIN = "#1f6368"     # secondary buttons
PLAIN_HOVER = "#2a7a80"
MATCHED = "#bfe8c9"
ERROR = "#ffb4a9"

# Fonts
FONT = "Segoe UI"
TITLE_FONT = "Georgia"