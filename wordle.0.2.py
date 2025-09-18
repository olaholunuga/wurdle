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

def main():
    # Pre-process
    word = get_random_word()

    # Process (main loop)
    for guess_num in range(1, 7):
        guess = input(f"\n Guess {guess_num}: ").upper()

        show_guess()
        if guess == word:
            break
    
    # Post-process
    else:
        game_over(...)