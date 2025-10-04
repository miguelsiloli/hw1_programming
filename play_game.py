import subprocess
import re

def get_dice_from_output(output):
    match = re.search(r"Your dice: \[(.*?)\]", output)
    if match:
        return [int(d.strip()) for d in match.group(1).split(",")]
    return []

def get_categories_from_output(output):
    categories = {}
    matches = re.findall(r"(\d+)\. (.*?): (\d+)", output)
    for match in matches:
        categories[int(match[0])] = {"name": match[1], "score": int(match[2])}
    return categories

def choose_best_category(categories):
    if not categories:
        return 1 # Default to 1 if no categories found
    return max(categories, key=lambda k: categories[k]["score"])

def keep_most_common_dice(dice):
    if not dice:
        return ""
    counts = {die: dice.count(die) for die in set(dice)}
    most_common_die = max(counts, key=counts.get)
    return str(most_common_die) * counts[most_common_die]


process = subprocess.Popen(["python3", "main.py"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

output = ""

for _ in range(13 * 3): # 13 rounds, 3 interactions per round (2 rerolls, 1 category choice)
    try:
        # Read until the process expects input
        while "Enter dice to keep" not in output and "Choose a category by number" not in output and process.poll() is None:
            output += process.stdout.read(1)

        print(output)

        if "Enter dice to keep" in output:
            dice = get_dice_from_output(output)
            keep = keep_most_common_dice(dice)
            process.stdin.write(keep + "\n")
            process.stdin.flush()
            output = ""
        elif "Choose a category by number" in output:
            categories = get_categories_from_output(output)
            choice = choose_best_category(categories)
            process.stdin.write(str(choice) + "\n")
            process.stdin.flush()
            output = ""

        if process.poll() is not None:
            break

    except Exception as e:
        print(f"An error occurred: {e}")
        break

# Capture any remaining output
stdout, stderr = process.communicate()
print(stdout)
print(stderr)