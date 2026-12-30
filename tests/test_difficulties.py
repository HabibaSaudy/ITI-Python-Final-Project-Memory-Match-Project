import unittest
import time
from game.TheGame import Game
from game.Difficulty import Difficulties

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
        games = [Game(symbols, "Easy"), Game(symbols, "Medium"), Game(symbols, "Hard")]
        self.assertEqual(len(games[0].board.cards),12)
        self.assertEqual(len(games[1].board.cards),16)
        self.assertEqual(len(games[2].board.cards),24)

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
        games = [Game(symbols, "Easy"), Game(symbols, "Medium"), Game(symbols, "Hard")]
        
        for game in games:
            a = 0
            b = find_different(game.board.cards, a)
            c = find_partner(game.board.cards, a)
            game.select_card(a)
            game.select_card(b)  # number of mismatched = 1
            game.hide_mismatch()
            game.start_time -= 1 # act as 1 second has passed 
            game.select_card(a)
            game.select_card(c)  # number of matched = 1
 
        self.assertEqual(games[0].score, 89)  # (100 - 10) - 1 = 89
        self.assertEqual(games[1].score, 179) # 2(100 - 10) - 1 = 179
        self.assertEqual(games[2].score, 269) # 3(100 - 10) - 1 = 269  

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