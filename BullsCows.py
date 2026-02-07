import random
from datetime import datetime


def Introduction():
    print("Hi there!")
    print("-" * 47)
    print("I\'ve generated a random 4 digit number for you.")
    print("Let\'s play a bulls and cows game.")
    print("-" * 47)
    print("Enter a number: ")
    print("-" * 47)

def Number_generator():

    digits = list("0123456789")
    first_digit = random.choice(digits[1:])
    digits.remove(first_digit)
    other_digits = random.sample(digits, 3)
    return first_digit + ''.join(other_digits)



def BullsCows(generated_number, entered_number):

    bulls = "bulls"
    cows = "cows"
    bulls_count = 0
    cows_count = 0

    for i, digit in enumerate(entered_number):
        if digit == generated_number[i]:
            bulls_count += 1
        elif digit in generated_number and digit != generated_number[i]:
            cows_count += 1

    if bulls_count == 1:
        bulls = "bull"
    if cows_count == 1:
        cows = "cow"

    print(f"{bulls_count} {bulls}, {cows_count} {cows}")
    print("-" * 47)



def Number_games(file="Statistics.txt"):

    try:
        with open(file, "r", encoding="utf-8") as f:
            return sum(1 for _ in f)
    except FileNotFoundError:
        return 0
    


def Statistics(number_attempts, delta_time, file="Statistics.txt"):

    total_seconds = int(delta_time.total_seconds())
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    formatted_time = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    number_game = Number_games(file) + 1
    item = f"Number of game: {number_game}, Number of valid attempts: {number_attempts}, Time: {formatted_time}\n"
    
    with open(file, "a", encoding="utf-8") as f:
        f.write(item)



def Main():

    generated_number = Number_generator()
    print(f"(The number to be guessed is: {generated_number})")
    start_time = datetime.now()
    number_found = False
    number_attempts = 0

    while not number_found:
        entered_number = input(">>> ")

        if not entered_number.isdigit():
            print("You didn't enter an integer, try again.")
            continue

        if len(entered_number) != 4:
            print("Your number must be exactly four digits long, try again.")
            continue

        if entered_number[0] == "0":
            print("Your number must not start with zero, try again.")
            continue

        if len(entered_number) != len(set(entered_number)):
            print("All digits must be unique, try again.")
            continue

        number_attempts += 1

        if entered_number == generated_number:
            print(f"Correct, you've guessed the right number\nin {number_attempts} valid guesses!")
            print("-" * 47)
            print("That's amazing!")
            number_found = True
            end_time = datetime.now()
            delta_time = end_time - start_time
            Statistics(number_attempts, delta_time, file="Statistics.txt")

        else:
            BullsCows(generated_number, entered_number)


if __name__ == "__main__":
    Introduction()
    Main()