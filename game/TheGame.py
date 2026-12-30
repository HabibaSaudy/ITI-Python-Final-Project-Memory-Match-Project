from game.Board import Board
import time

class Game:
    def __init__(self, symbols):
        self.board = Board(symbols)
        self.selected = []
        self.attempts = 0
        self.start_time = None
        self.end_time = None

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
            
                return "matched"
            else:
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