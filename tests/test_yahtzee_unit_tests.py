from unittest.mock import patch
from yahtzee import roll_dice, create_empty_scorecard, select_keep, reroll, has_straight, evaluate, choose, display_scorecard, play_round

def test_normal_roll():
    """Assert the returned list contains exactly 5 elements and each is an int between 1 and 6."""
    result = roll_dice(5)
    assert len(result) == 5
    for die in result:
        assert isinstance(die, int)
        assert 1 <= die <= 6

def test_reroll():
    """Assert the returned list contains exactly 2 elements and each is an int between 1 and 6."""
    result = roll_dice(2)
    assert len(result) == 2
    for die in result:
        assert isinstance(die, int)
        assert 1 <= die <= 6

def test_edge_case_zero_dice():
    """Assert the function returns an empty list when rolling 0 dice."""
    result = roll_dice(0)
    assert result == []

def test_edge_case_one_die():
    """Assert the returned list contains exactly 1 element and it is an int between 1 and 6."""
    result = roll_dice(1)
    assert len(result) == 1
    assert isinstance(result[0], int)
    assert 1 <= result[0] <= 6

def test_dictionary_creation():
    """Assert the returned object is a dictionary."""
    result = create_empty_scorecard()
    assert isinstance(result, dict)

def test_key_presence():
    """Check the returned dictionary for the presence and correctness of all 13 required keys."""
    result = create_empty_scorecard()
    assert len(result) == 13
    expected_keys = ['1', '2', '3', '4', '5', '6', 'three_of_a_kind', 'four_of_a_kind', 'full_house', 'four_straight', 'five_straight', 'yahtzee', 'chance']
    for key in expected_keys:
        assert key in result

def test_initial_values():
    """Assert the value for every key in the returned dictionary is None."""
    result = create_empty_scorecard()
    for key in result:
        assert result[key] is None

@patch('builtins.input', side_effect=["135"])
def test_basic_selection(mock_input):
    """Given dice = [1, 2, 3, 4, 5], simulate user input "135". Assert the function returns [1, 3, 5]."""
    dice = [1, 2, 3, 4, 5]
    result = select_keep(dice)
    assert sorted(result) == [1, 3, 5]

@patch('builtins.input', side_effect=["441"])
def test_selection_with_duplicates(mock_input):
    """Given dice = [4, 4, 2, 1, 4], simulate user input "441". Assert the function returns [4, 4, 1]."""
    dice = [4, 4, 2, 1, 4]
    result = select_keep(dice)
    assert sorted(result) == [1, 4, 4]

@patch('builtins.input', side_effect=["65432"])
def test_keeping_all_dice(mock_input):
    """Given dice = [6, 5, 4, 3, 2], simulate user input "65432". Assert the function returns [6, 5, 4, 3, 2]."""
    dice = [6, 5, 4, 3, 2]
    result = select_keep(dice)
    assert sorted(result) == [2, 3, 4, 5, 6]

@patch('builtins.input', side_effect=[""])
def test_keeping_no_dice(mock_input):
    """Given dice = [1, 1, 2, 2, 3], simulate user input "". Assert the function returns []."""
    dice = [1, 1, 2, 2, 3]
    result = select_keep(dice)
    assert result == []

@patch('builtins.input', side_effect=["126", "125"])
def test_invalid_input_dice_not_in_roll(mock_input):
    """Given dice = [1, 2, 3, 4, 5], simulate user input "126" then "125". Assert the function re-prompts and returns [1, 2, 5]."""
    dice = [1, 2, 3, 4, 5]
    result = select_keep(dice)
    assert sorted(result) == [1, 2, 5]

@patch('builtins.input', side_effect=["111", "11"])
def test_invalid_input_too_many_of_one_die(mock_input):
    """Given dice = [1, 1, 2, 3, 4], simulate user input "111" then "11". Assert the function re-prompts and then returns [1, 1]."""
    dice = [1, 1, 2, 3, 4]
    result = select_keep(dice)
    assert sorted(result) == [1, 1]


@patch('builtins.input', side_effect=["abc", "123"])
def test_invalid_input_non_numeric_characters(mock_input):
    """Given dice = [1, 2, 3, 4, 5], simulate user input "abc" then "123". Assert the function re-prompts and then returns [1, 2, 3]."""
    dice = [1, 2, 3, 4, 5]
    result = select_keep(dice)
    assert sorted(result) == [1, 2, 3]

def test_rerolling_some_dice():
    """Given dice = [1, 2, 3, 4, 5] and kept = [1, 3, 5]. Assert the returned list has a length of 5, contains the numbers 1, 3, and 5, and the other two numbers are between 1 and 6."""
    dice = [1, 2, 3, 4, 5]
    kept = [1, 3, 5]
    result = reroll(dice, kept)
    assert len(result) == 5
    assert 1 in result
    assert 3 in result
    assert 5 in result
    for die in result:
        assert 1 <= die <= 6

def test_rerolling_all_dice():
    """Given dice = [1, 2, 3, 4, 5] and kept = []. Assert the returned list has a length of 5 and all numbers in the list are between 1 and 6."""
    dice = [1, 2, 3, 4, 5]
    kept = []
    result = reroll(dice, kept)
    assert len(result) == 5
    for die in result:
        assert 1 <= die <= 6

def test_rerolling_no_dice():
    """Given dice = [1, 2, 3, 4, 5] and kept = [1, 2, 3, 4, 5]. Assert the returned list is [1, 2, 3, 4, 5]."""
    dice = [1, 2, 3, 4, 5]
    kept = [1, 2, 3, 4, 5]
    result = reroll(dice, kept)
    assert result == [1, 2, 3, 4, 5]

def test_positive_four_straight():
    assert has_straight([1, 2, 3, 4, 6], 4) is True

def test_positive_five_straight():
    assert has_straight([1, 2, 3, 4, 5], 5) is True

def test_positive_case_with_duplicates():
    assert has_straight([1, 1, 2, 3, 4], 4) is True

def test_positive_case_unordered():
    assert has_straight([6, 3, 4, 2, 5], 5) is True

def test_negative_case_gapped():
    assert has_straight([1, 2, 4, 5, 6], 5) is False

def test_negative_case_no_straight():
    assert has_straight([1, 1, 3, 3, 5], 4) is False

def test_edge_case_smallest_straight():
    assert has_straight([1, 2, 3, 4, 4], 4) is True

def test_edge_case_largest_straight():
    assert has_straight([2, 3, 4, 5, 6], 5) is True

def test_number_categories():
    dice = [2, 2, 2, 5, 6]
    scores = evaluate(dice)
    assert scores['1'] == 0
    assert scores['2'] == 6
    assert scores['5'] == 5
    assert scores['6'] == 6

def test_three_of_a_kind():
    dice_pass = [3, 3, 3, 4, 5]
    scores_pass = evaluate(dice_pass)
    assert scores_pass['three_of_a_kind'] == 18
    dice_fail = [1, 2, 3, 4, 5]
    scores_fail = evaluate(dice_fail)
    assert scores_fail['three_of_a_kind'] == 0

def test_four_of_a_kind():
    dice_pass = [4, 4, 1, 4, 4]
    scores_pass = evaluate(dice_pass)
    assert scores_pass['four_of_a_kind'] == 17
    dice_fail = [3, 3, 3, 4, 5]
    scores_fail = evaluate(dice_fail)
    assert scores_fail['four_of_a_kind'] == 0

def test_full_house():
    dice_pass = [2, 2, 5, 5, 5]
    scores_pass = evaluate(dice_pass)
    assert scores_pass['full_house'] == 25
    dice_fail = [2, 2, 2, 2, 5]
    scores_fail = evaluate(dice_fail)
    assert scores_fail['full_house'] == 0
    dice_yahtzee = [1, 1, 1, 1, 1]
    scores_yahtzee = evaluate(dice_yahtzee)
    assert scores_yahtzee['full_house'] == 0

def test_four_straight():
    dice_pass = [1, 2, 3, 4, 6]
    scores_pass = evaluate(dice_pass)
    assert scores_pass['four_straight'] == 30
    dice_fail = [1, 2, 3, 5, 6]
    scores_fail = evaluate(dice_fail)
    assert scores_fail['four_straight'] == 0

def test_five_straight():
    dice_pass = [2, 3, 4, 5, 6]
    scores_pass = evaluate(dice_pass)
    assert scores_pass['five_straight'] == 40
    dice_fail = [1, 2, 3, 4, 6]
    scores_fail = evaluate(dice_fail)
    assert scores_fail['five_straight'] == 0

def test_yahtzee():
    dice_pass = [6, 6, 6, 6, 6]
    scores_pass = evaluate(dice_pass)
    assert scores_pass['yahtzee'] == 50
    dice_fail = [1, 1, 1, 1, 2]
    scores_fail = evaluate(dice_fail)
    assert scores_fail['yahtzee'] == 0

def test_chance():
    dice = [1, 2, 4, 5, 6]
    scores = evaluate(dice)
    assert scores['chance'] == 18

@patch('builtins.input')
def test_valid_choice(mock_input):
    scores = {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0, '6': 0, 'three_of_a_kind': 18, 'four_of_a_kind': 0, 'full_house': 25, 'four_straight': 30, 'five_straight': 40, 'yahtzee': 0, 'chance': 18}
    used = {'1', 'chance'}
    available_categories = {i + 1: cat for i, cat in enumerate(scores) if cat not in used}
    choice_number = [k for k, v in available_categories.items() if v == 'full_house'][0]
    mock_input.side_effect = [str(choice_number)]
    category, score = choose(scores, used)
    assert category == 'full_house'
    assert score == 25

@patch('builtins.input')
def test_invalid_choice_out_of_bounds(mock_input):
    scores = {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0, '6': 0, 'three_of_a_kind': 18, 'four_of_a_kind': 0, 'full_house': 25, 'four_straight': 30, 'five_straight': 40, 'yahtzee': 0, 'chance': 18}
    used = {'1', 'chance'}
    available_categories = {i + 1: cat for i, cat in enumerate(scores) if cat not in used}
    choice_number = [k for k, v in available_categories.items() if v == 'full_house'][0]
    mock_input.side_effect = ['99', str(choice_number)]
    category, score = choose(scores, used)
    assert category == 'full_house'
    assert score == 25

@patch('builtins.input')
def test_invalid_choice_non_numeric(mock_input):
    scores = {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0, '6': 0, 'three_of_a_kind': 18, 'four_of_a_kind': 0, 'full_house': 25, 'four_straight': 30, 'five_straight': 40, 'yahtzee': 0, 'chance': 18}
    used = {'1', 'chance'}
    available_categories = {i + 1: cat for i, cat in enumerate(scores) if cat not in used}
    choice_number = [k for k, v in available_categories.items() if v == 'full_house'][0]
    mock_input.side_effect = ['abc', str(choice_number)]
    category, score = choose(scores, used)
    assert category == 'full_house'
    assert score == 25

@patch('builtins.input')
def test_logic_for_already_used_categories(mock_input):
    scores = {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0, '6': 0, 'three_of_a_kind': 18, 'four_of_a_kind': 0, 'full_house': 25, 'four_straight': 30, 'five_straight': 40, 'yahtzee': 0, 'chance': 18}
    used = {'1', 'chance', 'full_house'}
    available_categories = {i + 1: cat for i, cat in enumerate(scores) if cat not in used}
    choice_number = [k for k, v in available_categories.items() if v == 'three_of_a_kind'][0]
    mock_input.side_effect = [str(choice_number)]
    category, score = choose(scores, used)
    assert category != 'full_house'

def test_empty_scorecard_display(capsys):
    card = create_empty_scorecard()
    display_scorecard(card)
    captured = capsys.readouterr()
    assert "Upper Total:\t0" in captured.out
    assert "Bonus:\t\t0" in captured.out
    assert "Total Score:\t0" in captured.out

def test_partially_filled_scorecard_display(capsys):
    card = create_empty_scorecard()
    card['1'] = 3
    card['6'] = 24
    card['chance'] = 15
    display_scorecard(card)
    captured = capsys.readouterr()
    assert "1s:\t\t3" in captured.out
    assert "6s:\t\t24" in captured.out
    assert "Chance:\t15" in captured.out
    assert "Upper Total:\t27" in captured.out
    assert "Bonus:\t\t0" in captured.out
    assert "Total Score:\t42" in captured.out

def test_with_bonus_display(capsys):
    card = create_empty_scorecard()
    card['1'] = 3
    card['2'] = 6
    card['3'] = 9
    card['4'] = 12
    card['5'] = 15
    card['6'] = 18
    display_scorecard(card)
    captured = capsys.readouterr()
    assert "Upper Total:\t63" in captured.out
    assert "Bonus:\t\t35" in captured.out
    assert "Total Score:\t98" in captured.out

def test_with_bonus_over_63_display(capsys):
    card = create_empty_scorecard()
    card['1'] = 4
    card['2'] = 8
    card['3'] = 12
    card['4'] = 16
    card['5'] = 20
    card['6'] = 24
    display_scorecard(card)
    captured = capsys.readouterr()
    assert "Upper Total:\t84" in captured.out
    assert "Bonus:\t\t35" in captured.out
    assert "Total Score:\t119" in captured.out
