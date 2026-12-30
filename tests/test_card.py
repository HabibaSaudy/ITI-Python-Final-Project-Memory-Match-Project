import unittest
from game.Card import Card

class TestCard(unittest.TestCase):
    def test_new_card_is_hidden(self):
        card = Card("🐕")
        self.assertEqual(card.state, "hidden")

    def test_new_card_is_revealed(self):
        card = Card("🐕")
        card.reveal()
        self.assertEqual(card.state, "revealed")

    def test_new_card_is_mathced(self):
        card = Card("🐕")
        card.mark_matched()
        self.assertEqual(card.state, "hidden")
        card.reveal()
        card.mark_matched()
        self.assertEqual(card.state, "matched")

    def test_new_card_is_made_hidden(self):
        card = Card("🐕")
        card.reveal()
        card.hide()
        self.assertEqual(card.state, "hidden")

        card = Card("🦁")
        card.reveal()
        card.mark_matched()
        card.hide()
        self.assertEqual(card.state, "matched")

    
if __name__ == "__main__":
    unittest.main()