
from yahtzee import play_round, create_empty_scorecard, display_scorecard

def main():
    """
    Main function to run the Yahtzee game.
    """
    card = create_empty_scorecard()
    print("Welcome to Yahtzee!")
    for i in range(1, 14):
        print(f"\n--- Round {i} ---")
        display_scorecard(card)
        card = play_round(card)
    print("\n--- Final Scorecard ---")
    display_scorecard(card)
    print("\nGame Over!")

if __name__ == "__main__":
    main()

