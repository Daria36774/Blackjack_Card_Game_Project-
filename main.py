from game import Game



def main():
    print("Welcome to Blackjack!\n")
    game = Game()
    game.initial_deal()
    game.player_turn()
    game.dealer_turn()
    game.determine_winner()


if __name__ == "__main__":
    main()