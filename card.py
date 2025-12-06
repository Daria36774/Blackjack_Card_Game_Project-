class Card:
    """
    
    Reprezinta un card de joc

    Attributes:
        suit (str) : Tipul cartii (Hearts, Diamonds, Clubs, Spades)
        rank (str) : Valoarea cartii (2-10, J, Q, K, A)


    """


    def __init__(self, suit: str, rank: str):
        self.suit = suit
        self.rank = rank

    def __str__(self) ->str:
        return f"{self.rank} of {self.suit}"
    
    def value(self) ->int:
        """Returneaza valoarea cartii pentru Blackjack"""
        if self.rank in ["J", "Q", "K"]:
            return 10
        elif self.rank == "A":
            return 11
        else:
            return int(self.rank)