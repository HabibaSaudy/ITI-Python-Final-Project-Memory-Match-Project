import unittest
from game.board import Board

class TestBoard(unittest.TestCase):
    def test_generating_board(self):
        board = Board(['🐕', '🐈', '🐄', '🐟', '🐒', '🦁'])
        self.assertEqual(len(board.cards), 12)

    def test_symbol_count(self):
        board = Board(['🐕', '🐈', '🐄', '🐟', '🐒', '🦁'])
        values = [card.value for card in board.cards]
        for value in values:
            self.assertEqual(values.count(value), 2)

    def test_all_distinct_objects(self):
        board = Board(['🐕', '🐈', '🐄', '🐟', '🐒', '🦁'])
        self.assertEqual(len(set(board.cards)), 12)

    def test_all_not_matched(self):
        board = Board(['🐕', '🐈', '🐄', '🐟', '🐒', '🦁'])
        self.assertEqual(board.all_matched(), False)
        
    def test_all_matched(self):
        board = Board(['🐕', '🐈', '🐄', '🐟', '🐒', '🦁'])
        for card in board.cards:
            card.reveal()
            card.mark_matched()
        self.assertEqual(board.all_matched(), True)

    def test_board_is_shuffled(self):
        symbols = ["A", "B", "C"]

        original = ["A", "A", "B", "B", "C", "C"]
        board = Board(symbols)

        shuffled = [card.value for card in board.cards]

        self.assertNotEqual(original, shuffled)

if __name__ == "__main__":
    unittest.main()