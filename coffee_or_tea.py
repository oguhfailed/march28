import random


def choose_drink():
    questions = [
        ("Do you want something with more caffeine? (yes/no): ", "coffee", "tea"),
        ("Do you prefer a bitter taste? (yes/no): ", "coffee", "tea"),
        ("Are you feeling tired and need a strong boost? (yes/no): ", "coffee", "tea"),
        ("Do you want a more calming drink? (yes/no): ", "tea", "coffee"),
        ("Do you prefer a lighter flavor? (yes/no): ", "tea", "coffee"),
    ]

    score = {"coffee": 0, "tea": 0}

    print("Let's help you decide: Coffee or Tea?\n")

    for question, yes_drink, no_drink in questions:
        answer = input(question).strip().lower()
        if answer == "yes":
            score[yes_drink] += 1
        elif answer == "no":
            score[no_drink] += 1
        else:
            print("  (Invalid answer, skipping...)")

    print()

    if score["coffee"] > score["tea"]:
        choice = "Coffee"
    elif score["tea"] > score["coffee"]:
        choice = "Tea"
    else:
        choice = random.choice(["Coffee", "Tea"])
        print("It's a tie! Randomly picking for you...")

    print(f"You should drink: {choice}! Enjoy!")
    return choice


if __name__ == "__main__":
    choose_drink()
