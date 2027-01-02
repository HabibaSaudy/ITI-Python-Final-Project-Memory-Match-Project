import unittest
from game.the_game import Game
from game.difficulty import DIFFICULTIES

symbols = ['🐕', '🐈', '🐄', '🐟', '🐒', '🦁', '🐻', '🐴', '🐑', '🐔', '🐐', '🐇']

def find_partner(cards, a):
    for i in range(len(cards)):
        if i != a and cards[i].value == cards[a].value:
            return i

def find_different(cards, a):
    for i in range(len(cards)):
        if cards[i].value != cards[a].value:
            return i

class TestDifficulties(unittest.TestCase):
    
    def test_board_difficulty_dependency(self):
        for difficulty, settings in DIFFICULTIES.items():
            game = Game(symbols, difficulty)

            expected_cards = settings["rows"] * settings["columns"]

            self.assertEqual(len(game.board.cards), expected_cards)

    def test_score(self):
        game = Game(symbols , "Easy")
        a = 0
        b = find_different(game.board.cards, a)
        c = find_partner(game.board.cards, a)
        game.select_card(a)
        game.select_card(b)  # number of mismatched = 1
        game.hide_mismatch()
        game.start_time -= 1 # act as 1 second has passed 
        game.select_card(a)
        game.select_card(c)  # number of matched = 1
        # score = 100 - 10 - 1
        self.assertEqual(game.score, 89)

    def test_score_difficulties(self):
        for difficulty, settings in DIFFICULTIES.items():
            game = Game(symbols, difficulty)

            a = 0
            b = find_different(game.board.cards, a)
            c = find_partner(game.board.cards, a)

            game.select_card(a)
            game.select_card(b)
            game.hide_mismatch()

            game.start_time -= 1

            game.select_card(a)
            game.select_card(c)

            expected_score = settings["xPoints"] * 90 - 1

            self.assertEqual(game.score, expected_score)

    def test_score_is_never_negative(self):
        game = Game(symbols, "Easy")
        b = find_different(game.board.cards, 0)
        game.select_card(0)
        game.select_card(b)
        self.assertEqual(game.score, 0)

    def test_perfect_game(self):
        game = Game(symbols, "Easy")
        cards = game.board.cards
        for i in range(len(cards)):
            if cards[i].state == "hidden":
                game.select_card(i)
                game.select_card(find_partner(cards, i))
        self.assertTrue(game.is_complete())
        self.assertEqual(game.score, 600)   # 6 pairs, under 1 second

if __name__ == "__main__":
    unittest.main()