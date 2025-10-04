
import random

def roll_dice(n: int) -> list[int]:
    """
    Simulates rolling n standard six-sided dice and returns the results in a list.


    • Implement a function to simulate rolling n dice, each with a value
    between 1 and 6.
    • Use the random module to generate random integers between 1 and 6
    """
    return [random.randint(1, 6) for _ in range(n)]

def create_empty_scorecard() -> dict[str, int | None]:
    """
    Generates a standard Yahtzee scorecard structure with all 13 scoring categories set to an unscored state (None).

    • Initialize and return an empty scorecard as a dictionary.
    • Each key should be initialized to None

    """
    return {
        '1': None, '2': None, '3': None, '4': None, '5': None, '6': None,
        'three_of_a_kind': None, 'four_of_a_kind': None, 'full_house': None,
        'four_straight': None, 'five_straight': None, 'yahtzee': None, 'chance': None
    }

def select_keep(dice: list[int]) -> list[int]:
    """
    This function is interactive. It prints the current dice roll and prompts the user for a string of digits
    corresponding to the dice they want to keep. The function validates that the user's selection is a valid
    subset of the dice available. It re-prompts on invalid input.

    • Prompt the user to select which dice to keep.
    • Use input() to read user input from the terminal/console. Users are
    expected to enter a string like “333” to select the dice they want to
    keep.
    • Ensure the input only contains valid dice numbers from the current
    roll.
    • Return the selected dice as a list
    """
    while True:
        try:
            print(f"Your dice: {dice}")
            keep_input = input("Enter dice to keep (e.g., 135): ")
            kept_dice = [int(d) for d in keep_input]
            temp_dice = dice.copy()
            for die in kept_dice:
                if die in temp_dice:
                    temp_dice.remove(die)
                else:
                    raise ValueError
            return kept_dice
        except ValueError:
            print("Invalid input. Please enter only digits from your dice roll.")

def reroll(dice: list[int], kept: list[int]) -> list[int]:
    """
    Calculates the number of dice to reroll by taking the difference in length between the full hand (dice)
    and the kept hand. It rolls that many new dice and returns a new list containing both the kept and the new dice.

    • Reroll the dice that were not kept.
    • Calculate the number of dice to reroll, generate new random dice,
    and return the combined dice roll.

    """
    reroll_count = len(dice) - len(kept)
    new_dice = roll_dice(reroll_count)
    return kept + new_dice

def has_straight(dice: list[int], length: int) -> bool:
    """
    Determines if the unique dice values form a consecutive sequence of at least the given length.


    • Determine if the dice contain a straight of a specified length.
    • Sort the unique dice values and check if there is a sequence of "length"
    consecutive numbers.
    """
    unique_dice = sorted(list(set(dice)))
    if len(unique_dice) < length:
        return False
    for i in range(len(unique_dice) - length + 1):
        is_straight = True
        for j in range(length - 1):
            if unique_dice[i+j+1] != unique_dice[i+j] + 1:
                is_straight = False
                break
        if is_straight:
            return True
    return False

def evaluate(dice: list[int]) -> dict[str, int]:
    """
    Calculates the score for the dice roll for every possible category and returns them in a dictionary.
    A score of 0 is assigned if the dice do not meet a category's criteria.

    • Calculate and return scores for all possible categories based on the
    current dice roll.
    • For each number category (1-6), sum the dice showing that number.
    • For "three_of_a_kind", check if at least three dice show the same
    number and sum all dice if true.
    • For "four_of_a_kind", check if at least four dice show the same
    number and sum all dice if true.
    • For "full_house", check if there are three of one number and two of
    another, and return 25 if true.
    • For "four_straight" and "five_straight", check for sequences of four or
    five consecutive numbers, respectively, and return 30 or 40 if true.
    • For ‘yahtzee’, check if all five dice show the same number and return
    50 if true.
    • For ‘chance’, sum all dice.
    """
    scores = create_empty_scorecard()
    # Upper section
    for i in range(1, 7):
        scores[str(i)] = dice.count(i) * i

    # Lower section
    counts = {die: dice.count(die) for die in set(dice)}
    total_sum = sum(dice)

    if any(c >= 3 for c in counts.values()):
        scores['three_of_a_kind'] = total_sum
    else:
        scores['three_of_a_kind'] = 0

    if any(c >= 4 for c in counts.values()):
        scores['four_of_a_kind'] = total_sum
    else:
        scores['four_of_a_kind'] = 0

    if sorted(counts.values()) == [2, 3]:
        scores['full_house'] = 25
    else:
        scores['full_house'] = 0

    if has_straight(dice, 4):
        scores['four_straight'] = 30
    else:
        scores['four_straight'] = 0

    if has_straight(dice, 5):
        scores['five_straight'] = 40
    else:
        scores['five_straight'] = 0

    if any(c == 5 for c in counts.values()):
        scores['yahtzee'] = 50
    else:
        scores['yahtzee'] = 0

    scores['chance'] = total_sum
    return scores

def choose(scores: dict[str, int], used: set[str]) -> tuple[str, int]:
    """
    Displays a numbered list of available (not in used) scoring categories and their potential scores.
    Prompts the user to select one by number. Re-prompts if the user enters an invalid number or
    chooses an already used category.

    • Present the available scoring options to the user and get their selection.
    • The code should reject the user choice if a category has already been
    chosen.
    • Display a list of available scoring options and prompt the user to
    choose one by entering the corresponding number

    """
    while True:
        print("Available categories:")
        available_categories = {i + 1: cat for i, cat in enumerate(scores) if cat not in used}
        for i, cat in available_categories.items():
            print(f"{i}. {cat}: {scores[cat]}")
        try:
            choice = int(input("Choose a category by number: "))
            if choice in available_categories:
                category = available_categories[choice]
                return category, scores[category]
            else:
                print("Invalid choice. Please select a number from the list.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def display_scorecard(card: dict[str, int | None]) -> None:
    """
    Prints a formatted view of the scorecard. It shows each category and its score (or is blank if None).
    It calculates and displays the Upper Section Total, the Upper Section Bonus (35 points if the total is 63 or more),
    and the final Total Score.

    • Display the current state of the scorecard.
    • Iterate through the scorecard dictionary and print each category and
    its score.
    • Calculate and display the upper section total, bonus, and total score.

    """
    upper_total = 0
    for i in range(1, 7):
        if card[str(i)] is not None:
            upper_total += card[str(i)]

    bonus = 35 if upper_total >= 63 else 0
    lower_total = 0
    for cat in ['three_of_a_kind', 'four_of_a_kind', 'full_house', 'four_straight', 'five_straight', 'yahtzee', 'chance']:
        if card[cat] is not None:
            lower_total += card[cat]

    total_score = upper_total + bonus + lower_total

    print("--- Yahtzee Scorecard ---")
    for i in range(1, 7):
        print(f"{i}s:\t\t{card.get(str(i), '')}")
    print(f"Upper Total:\t{upper_total}")
    print(f"Bonus:\t\t{bonus}")
    print("-------------------------")


    for cat in ['three_of_a_kind', 'four_of_a_kind', 'full_house', 'four_straight', 'five_straight', 'yahtzee', 'chance']:
        print(f"{cat.replace('_', ' ').title()}:\t{card.get(cat, '')}")

        
    print("-------------------------")
    print(f"Total Score:\t{total_score}")

def play_round(card: dict[str, int | None]) -> dict[str, int | None]:
    """
    Manages the flow of a single Yahtzee round.
    """
    dice = roll_dice(5)
    for i in range(2):
        print(f"Roll {i+1}: {dice}")
        kept = select_keep(dice)
        if len(kept) == 5:
            break
        dice = reroll(dice, kept)

    print(f"Final roll: {dice}")
    scores = evaluate(dice)
    used_categories = {k for k, v in card.items() if v is not None}
    category, score = choose(scores, used_categories)
    card[category] = score
    return card
