"""Number Guessing Game: guess the secret number before your attempts run out."""

import random

# Each level has its own range (1 to "high") and attempt limit.
LEVELS = {
    "1": {"name": "Easy", "high": 50, "attempts": 10},
    "2": {"name": "Medium", "high": 100, "attempts": 7},
    "3": {"name": "Hard", "high": 500, "attempts": 9},
}


def choose_level():
    """Ask until the player picks a valid level."""
    print("\nChoose a difficulty:")
    for key, level in LEVELS.items():
        print(f"  {key}. {level['name']:<6} (1-{level['high']}, {level['attempts']} attempts)")

    while True:
        choice = input("Enter 1, 2 or 3: ").strip()
        if choice in LEVELS:
            return LEVELS[choice]
        print("That is not a level. Please try again.")


def get_guess(high):
    """Ask until the player types a whole number from 1 to high."""
    while True:
        text = input("Your guess: ").strip()
        try:
            guess = int(text)
        except ValueError:
            print(f"Please type a whole number from 1 to {high}.")
            continue

        if 1 <= guess <= high:
            return guess
        print(f"Out of range. Pick a number from 1 to {high}.")


def play_round(level):
    """Play one game. Invalid input does not use up an attempt."""
    high = level["high"]
    limit = level["attempts"]
    secret = random.randint(1, high)
    attempts = 0

    print(f"\n{level['name']} mode: I picked a number from 1 to {high}.")
    print(f"You have {limit} attempts.")

    while attempts < limit:
        guess = get_guess(high)
        attempts += 1

        if guess == secret:
            print(f"Correct! You won. Total attempts: {attempts}")
            return

        hint = "Too High" if guess > secret else "Too Low"
        print(f"{hint} ({limit - attempts} attempts left)")

    print(f"Out of attempts! The number was {secret}. Total attempts: {attempts}")


def main():
    print("=== Number Guessing Game ===")
    try:
        while True:
            play_round(choose_level())
            if input("\nPlay again? (y/n): ").strip().lower() != "y":
                break
    except (KeyboardInterrupt, EOFError):
        print()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
