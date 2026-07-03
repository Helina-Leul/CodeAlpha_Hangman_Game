"""
Hangman Game
CodeAlpha Python Programming Internship

Author: Your Name

Description:
A console-based Hangman game where the player guesses
a hidden word one letter at a time.

Features:
- Random word selection
- ASCII Hangman graphics
- Input validation
- Tracks guessed letters
- Shows remaining attempts
- Win/Lose detection
- Replay option
"""

import random
from words import WORDS

# ==========================
# Game Configuration
# ==========================

MAX_INCORRECT_GUESSES = 6

# ==========================
# Hangman ASCII Art
# ==========================

HANGMAN_PICS = [
r"""
 +---+
 |   |
     |
     |
     |
     |
=========
""",
r"""
 +---+
 |   |
 O   |
     |
     |
     |
=========
""",
r"""
 +---+
 |   |
 O   |
 |   |
     |
     |
=========
""",
r"""
 +---+
 |   |
 O   |
/|   |
     |
     |
=========
""",
r"""
 +---+
 |   |
 O   |
/|\  |
     |
     |
=========
""",
r"""
 +---+
 |   |
 O   |
/|\  |
/    |
     |
=========
""",
r"""
 +---+
 |   |
 O   |
/|\  |
/ \  |
     |
=========
"""
]

# ==========================
# Functions
# ==========================

def choose_word():
    """
    Select and return a random word.
    """
    return random.choice(WORDS)


def display_word(secret_word, guessed_letters):
    """
    Return the word with guessed letters revealed.
    Example:
    Secret Word: python
    Guessed: p, o
    Output: p _ _ _ o _
    """
    display = []

    for letter in secret_word:
        if letter in guessed_letters:
            display.append(letter)
        else:
            display.append("_")

    return " ".join(display)


def get_valid_guess(guessed_letters):
    """
    Prompt the user until a valid letter is entered.
    """

    while True:

        guess = input("Enter a letter: ").lower().strip()

        if len(guess) != 1:
            print("Please enter ONLY one letter.\n")
            continue

        if not guess.isalpha():
            print("Please enter a valid alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        return guess


def play_game():
    """
    Run one complete Hangman game.
    """

    secret_word = choose_word()

    guessed_letters = []

    incorrect_guesses = 0

    print("\n" + "=" * 50)
    print("WELCOME TO HANGMAN")
    print("=" * 50)

    while incorrect_guesses < MAX_INCORRECT_GUESSES:

        print(HANGMAN_PICS[incorrect_guesses])

        print("Word:")
        print(display_word(secret_word, guessed_letters))

        print("\nGuessed Letters:",
              " ".join(sorted(guessed_letters)) if guessed_letters else "None")

        print(f"Remaining Attempts: {MAX_INCORRECT_GUESSES - incorrect_guesses}")

        guess = get_valid_guess(guessed_letters)

        guessed_letters.append(guess)

        if guess in secret_word:
            print("\nCorrect!\n")
        else:
            incorrect_guesses += 1
            print("\nWrong Guess!\n")

        if all(letter in guessed_letters for letter in secret_word):

            print(HANGMAN_PICS[incorrect_guesses])

            print("\nCongratulations!")

            print(f"You guessed the word: {secret_word}")

            return

    print(HANGMAN_PICS[MAX_INCORRECT_GUESSES])

    print("\nGame Over!")

    print(f"The correct word was: {secret_word}")


def play_again():
    """
    Ask the player whether to play another game.
    """

    while True:

        answer = input("\nDo you want to play again? (y/n): ").lower().strip()

        if answer in ("y", "yes"):
            return True

        if answer in ("n", "no"):
            return False

        print("Please enter y or n.")


def main():
    """
    Main program.
    """

    print("=" * 50)
    print("CodeAlpha Python Internship")
    print("Hangman Game")
    print("=" * 50)

    while True:

        play_game()

        if not play_again():
            print("\nThank you for playing!")
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
