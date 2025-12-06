
from deck import Deck
from player import Player

class Game:
    """
    Logica jocului Blackjack
    """
    def __init__(self):
        self.deck = Deck()
        self.player = Player("Player")
        self.dealer = Player("Dealer")

    def initial_deal(self):
        for _ in range(2):
            self.player.add_card(self.deck.deal_card())
            self.dealer.add_card(self.deck.deal_card())

    def show_hands(self, reveal_dealer=False):
        print(f"{self.player.name}: {self.player.show_hand()} (Score: {self.player.calculate_score()})")
        if reveal_dealer:
            print(f"{self.dealer.name}: {self.dealer.show_hand()} (Score: {self.dealer.calculate_score()})")
        else:
            print(f"{self.dealer.name}: {self.dealer.hand[0]}, ?")

    def player_turn(self):
        while True:
            self.show_hands()
            choice = input("Do you want to hit or stand? (h/s): ").lower()
            if choice == 'h':
                self.player.add_card(self.deck.deal_card())
                if self.player.calculate_score() > 21:
                    print("Bust! You exceeded 21.")
                    break
            elif choice == 's':
                break
            else:
                print("Invalid choice. Please enter 'h' or 's'.")

    def dealer_turn(self):
        while self.dealer.calculate_score() < 17:
            card = self.dealer.add_card(self.deck.deal_card())
            if card:
               self.dealer.add_card(card)
            else:
               break

    def determine_winner(self):
        player_score = self.player.calculate_score()
        dealer_score = self.dealer.calculate_score()
        print("\nFinal hands:")
        self.show_hands(reveal_dealer=True)
        if player_score > 21:
            print("Dealer wins!")
        elif dealer_score > 21 or player_score > dealer_score:
            print("Player wins!")
        elif player_score < dealer_score:
            print("Dealer wins!")
        else:
            print("It's a tie!")
