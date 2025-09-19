#!/bin/env python3
import pathlib
import random
from string import ascii_letters

def get_random_word():
    """choose a word at random from an existing word list
       Ensure that the word is five letters long
    """
    wordlist = pathlib.Path("wordlist2.txt")
    words = [
        word.upper()
        for word in wordlist.read_text(encoding="utf-8").split("\n")
        if len(word) == 5 and all(letter in ascii_letters for letter in word)
    ]
    return random.choice(words)

def show_guess(guess, word):
    """show the user's guess on the terminal and classify all letters.

    ## Example:

    >>> show_guess("CRANE", "SNAKE")
     Correct letters: A, E
     Misplaced letters: N
     Wrong letters: C, R
    """
    correct_letters = {
        letter for letter, correct in zip(guess, word) if letter == correct
    }
    misplaced_letter = set(guess) & set(word) - correct_letters
    wrong_letters = set(guess) - set(word)

    print(" Correct letters:", ", ".join(sorted(correct_letters)))
    print(" Misplaced letters:", ", ".join(sorted(misplaced_letter)))
    print(" Wrong letters:", ", ".join(sorted(wrong_letters)))

def game_over(word):
    print(f"The word was: {word}")

def main():
    # Pre-process
    word = get_random_word()

    # Process (main loop)
    for guess_num in range(1, 7):
        guess = input(f"\n Guess {guess_num}: ").upper()
        if guess == word:
            break
        show_guess(guess, word)
    # Post-process
    else:
        game_over(word)

if __name__ == "__main__":
    main()