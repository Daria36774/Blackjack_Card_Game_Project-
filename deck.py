import random
from card import Card

class Deck:
    """Reprezinta un pachet de 52 de carti"""


    def __init__(self):
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        ranks = [str(n) for n in range(2, 11)] + ["J", "Q", "K", "A"]
        self.cards = [Card(suit,rank) for suit in suits for rank in ranks]
        self.shuffle()

    def shuffle(self) ->None:
        random.shuffle(self.cards)

    def deal_card(self) ->Card:
        return self.cards.pop() if self.cards else None