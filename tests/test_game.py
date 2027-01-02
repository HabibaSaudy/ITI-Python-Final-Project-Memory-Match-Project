import time
import unittest
from game.the_game import Game

symbols = ['🐕', '🐈', '🐄', '🐟', '🐒', '🦁', '🐻', '🐴', '🐑', '🐔', '🐐', '🐇']

def find_partner(cards, a):
    for i in range(len(cards)):
        if i != a and cards[i].value == cards[a].value:
            return i

def find_different(cards, a):
    for i in range(len(cards)):
        if cards[i].value != cards[a].value:
            return i

class TestBoard(unittest.TestCase):
    def test_third_card_is_ignored(self):
        game = Game(symbols, "Easy")
        a = 0
        b = find_different(game.board.cards , a)
        c = next(i for i in range(len(game.board.cards)) if i not in (a, b))

        game.select_card(a)
        game.select_card(b)
        self.assertEqual(game.select_card(c), "ignored")
        self.assertEqual(game.board.cards[c].state, "hidden")

    def test_cards_correctly_mathced(self):
        game = Game(symbols, "Easy")
        a = 0
        game.select_card(a)
        b = find_partner(game.board.cards, a)
        game.select_card(b)
        self.assertEqual(game.board.cards[a].state, "matched")
        self.assertEqual(game.board.cards[b].state, "matched")
        

    def test_mismatch_case(self):
        game = Game(symbols, "Easy")
        a = 0
        b = find_different(game.board.cards , a)
        game.select_card(a)
        game.select_card(b)
        self.assertEqual(game.board.cards[a].state, "revealed")
        self.assertEqual(game.board.cards[b].state, "revealed")         

    def test_hide_mismatch_case(self):
        game = Game(symbols, "Easy")
        a = 0
        b = find_different(game.board.cards , a)
        game.select_card(a)
        game.select_card(b)
        game.hide_mismatch()
        self.assertEqual(game.board.cards[a].state, "hidden")
        self.assertEqual(game.board.cards[b].state, "hidden")         


    def test_outputs(self):
        game = Game(symbols, "Easy")
        a = 0
        result = game.select_card(a)
        self.assertEqual(result, "first")

        b = find_partner(game.board.cards , a)
        result = game.select_card(b)
        self.assertEqual(result, "matched")
        self.assertEqual(game.board.cards[a].state, "matched")
        self.assertEqual(game.board.cards[b].state, "matched")

        # a new pair of hidden cards that don't match
        c = find_different(game.board.cards , a)
        d = next(i for i in range(len(game.board.cards))
                 if i not in (a, b) and game.board.cards[i].value != game.board.cards[c].value)
        game.select_card(c)
        result = game.select_card(d)
        self.assertEqual(result, "mismatch")
        self.assertEqual(game.board.cards[c].state, "revealed")
        self.assertEqual(game.board.cards[d].state, "revealed")
        game.hide_mismatch()
        self.assertEqual(game.board.cards[c].state, "hidden")
        self.assertEqual(game.board.cards[d].state, "hidden")     

    def test_timer_not_started(self):
        game = Game(symbols, "Easy")
        self.assertEqual(game.elapsed_time(), 0)

    def test_time_stops_after_completion(self):
        game = Game(symbols, "Easy")

        cards = game.board.cards

        for index, card in enumerate(cards):
            if card.state == "hidden":
                matching_index = next(
                    i for i in range(index + 1, len(cards))
                    if cards[i].value == card.value
                )

                game.select_card(index)
                game.select_card(matching_index)

        self.assertTrue(game.is_complete())

        first = game.elapsed_time()
        time.sleep(0.05)

        self.assertEqual(game.elapsed_time(), first) 
    

if __name__ == "__main__":
    unittest.main()