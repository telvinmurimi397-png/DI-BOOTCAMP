import random


def number_guessing_game():
    random_number = random.randint(1, 100)
    max_attempts = 7

    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100. You have {max_attempts} attempts.\n")

    guessed_correctly = False

    for attempt in range(1, max_attempts + 1):
        guess = int(input(f"Attempt {attempt}/{max_attempts} - Enter your guess: "))

        if guess < random_number:
            print("Too low!\n")
        elif guess > random_number:
            print("Too high!\n")
        else:
            print(f"Congratulations! You guessed the correct number ({random_number})!")
            guessed_correctly = True
            break

    if not guessed_correctly:
        print(f"Game over! You've run out of attempts. The correct number was {random_number}.")


# Run the game
number_guessing_game()