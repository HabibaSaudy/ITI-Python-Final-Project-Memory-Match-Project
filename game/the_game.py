"""Implement the Memory Match game logic and scoring system."""

import time

from game.board import Board
from game.difficulty import DIFFICULTIES


class Game:
    """Manage a Memory Match session, selections, and scoring."""    
    
    def __init__(self, symbols, difficulty):
        """Initialize a game with the selected difficulty.

        Args:
            symbols: Available symbols for creating card pairs.
            difficulty (str): Selected difficulty level.
        """
        self.level = difficulty
        self.difficulty = DIFFICULTIES[difficulty]
        pairs = self.calculate_pairs()
        self.board = Board(symbols[:pairs])
        self.selected = []
        self.attempts = 0
        self.score = 0
        self.matched = 0
        self.mismatched = 0
        self.start_time = None
        self.end_time = None


    def calculate_pairs(self):
        """Calculate the number of pairs based on board dimensions.

        Returns:
            int: Total number of card pairs.
        """        
        return (self.difficulty["rows"] * self.difficulty["columns"]) // 2

    def select_card(self, index):  
        """Process a player's card selection.

        Args:
            index (int): Index of the selected card.

        Returns:
            str: Selection result: 'ignored', 'first',
                 'matched', or 'mismatch'.
        """         
        if self.start_time == None :
            self.start_time = time.monotonic()

        card = self.board.get_card(index)    

        if (card.state != "hidden") or (len(self.selected)==2):
            return "ignored"

        elif len(self.selected) == 0:
            card.reveal()
            self.selected.append(card)
            return "first"
        
        else :
            card.reveal()
            self.selected.append(card)
            self.attempts+=1

            if self.selected[0].value == self.selected[1].value:
                for card in self.selected:
                    card.mark_matched()
                self.selected.clear()
            
                if self.start_time != None and self.is_complete():
                    self.end_time = time.monotonic()
                self.matched +=1
                self.update_score()
                return "matched"
            else:
                self.mismatched +=1
                self.update_score()
                return "mismatch"

    def hide_mismatch(self):
        """Hide both selected cards after an unsuccessful match."""        
        if len(self.selected) == 2:
            for card in self.selected:
                card.hide()
            self.selected.clear()

    def is_complete(self):
        """Check whether the player has matched all card pairs.

        Returns:
            bool: True if the game is complete, False otherwise.
        """        
        return self.board.all_matched()

    def elapsed_time(self):
        """Calculate the elapsed game time in seconds.

        Returns:
            float: Elapsed time since the first card selection.
        """        
        if self.start_time is None:
            return 0
        
        if self.end_time is not None:
            return self.end_time - self.start_time
        
        return time.monotonic() - self.start_time

    def update_score(self):
        """Update the player's score based on performance and time."""        
        multiplier = self.difficulty["xPoints"]
        time_penalty = int(self.elapsed_time()) 
        points = multiplier * (100 * self.matched - 10 * self.mismatched)
        self.score = max(0, points - time_penalty)