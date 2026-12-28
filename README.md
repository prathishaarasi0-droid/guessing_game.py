# Number Guessing Game

A command-line game in Python. The computer picks a random number and gives hints until you guess it or run out of attempts.

## Features

- "Too High" / "Too Low" hint after every wrong guess
- Attempt counter, with the total shown at the end
- Letters, decimals, empty input and out-of-range numbers never crash the game and do not use up an attempt
- Three difficulty levels
- Play again without restarting

| Level  | Range | Attempts |
|--------|-------|----------|
| Easy   | 1-50  | 10       |
| Medium | 1-100 | 7        |
| Hard   | 1-500 | 9        |

## How to run

You need Python 3.6 or newer. No extra packages are required.

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python guessing_game.py
```

On macOS or Linux, use `python3 guessing_game.py` if `python` is not found.

Press `Ctrl+C` to quit at any time.

## Sample game

```text
=== Number Guessing Game ===

Choose a difficulty:
  1. Easy   (1-50, 10 attempts)
  2. Medium (1-100, 7 attempts)
  3. Hard   (1-500, 9 attempts)
Enter 1, 2 or 3: 2

Medium mode: I picked a number from 1 to 100.
You have 7 attempts.
Your guess: 50
Too High (6 attempts left)
Your guess: hello
Please type a whole number from 1 to 100.
Your guess: 25
Too Low (5 attempts left)
Your guess: 
Please type a whole number from 1 to 100.
Your guess: 37
Correct! You won. Total attempts: 3

Play again? (y/n): n
Thanks for playing!
```
