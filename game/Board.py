"""Define the game board and its card management operations."""
import random

from game.card import Card

class Board:
    """Represent a board containing shuffled pairs of cards."""

    def __init__(self, symbols):
        """Create two cards for each symbol and shuffle the board.

        Args:
            symbols: A list of symbols used to create card pairs.
        """        
        self.cards = []

        for symbol in symbols:
            self.cards.append(Card(symbol))
            self.cards.append(Card(symbol))

        random.shuffle(self.cards)

    def get_card(self, index):
        """Retrieve a card at the specified position.

        Args:
            index (int): The card's position on the board.

        Returns:
            Card: The card at the specified index.
        """
        return self.cards[index]

    def all_matched(self):
        """Check whether all cards have been matched.

        Returns:
            bool: True if every card is matched, False otherwise.
        """        
        return all(card.state=="matched" for card in self.cards)