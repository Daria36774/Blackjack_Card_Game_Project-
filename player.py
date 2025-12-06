from typing import List
from card import Card

class Player:
    """Reprezinta un jucator"""

    def __init__(self, name:str):
        self.name = name
        self.hand: List[Card] =[]

    def add_card(self, card):
        self.hand.append(card)

    def show_hand(self):
        return ", ".join(str(card) for card in self.hand)
    
    def calculate_score(self) ->int:
        """Calculeaza scorul Blackjack"""
        score = 0
        ace_count = 0

        for card in self.hand:
            val = card.value()
            if val == 11:
                ace_count += 1
            score += val

            # Ajustare As
            while score >21 and ace_count >0:
                score -= 10
                ace_count -= 1
            return score