import time

from game.Board import Board
from game.Difficulty import Difficulties

class Game:
    def __init__(self, symbols, difficulty):
        self.selected = []
        self.attempts = 0
        self.score = 0
        self.matched = 0
        self.mismatched = 0
        self.start_time = None
        self.end_time = None
        self.level = difficulty
        self.difficulty = Difficulties[difficulty]
        pairs = self.calculate_pairs()
        self.board = Board(symbols[:pairs])


    def calculate_pairs(self):
        return (self.difficulty["rows"] * self.difficulty["columns"]) // 2

    def select_card(self, index):   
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
        if len(self.selected) == 2:
            for card in self.selected:
                card.hide()
            self.selected.clear()

    def is_complete(self):
        return self.board.all_matched()

    def elapsed_time(self):
        if self.start_time is None:
            return 0
        
        if self.end_time is not None:
            return self.end_time - self.start_time
        
        return time.monotonic() - self.start_time

    def update_score(self):
        multplier = self.difficulty["xPoints"]
        time_penality = int(self.elapsed_time()) 
        points = multplier * (100 * self.matched - 10 * self.mismatched)
        self.score = max(0, points - time_penality)