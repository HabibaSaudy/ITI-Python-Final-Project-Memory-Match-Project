import random
from game.Card import Card

class Board:
    def __init__(self, symbols):
        self.cards = []

        for symbol in symbols:
            self.cards.append(Card(symbol))
            self.cards.append(Card(symbol))

        random.shuffle(self.cards)

    def get_card(self, index):
        return self.cards[index]

    def all_matched(self):
        return all(card.state=="matched" for card in self.cards)