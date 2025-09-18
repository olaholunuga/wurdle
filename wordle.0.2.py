#!/bin/env python3

def main():
    # Pre-process
    word = get_random_word(...)

    # Process (main loop)
    for guess_num in range(1, 7):
        guess = input(f"\n Guess {guess_num}: ").upper()

        show_guess()
        if guess == word:
            break
    
    # Post-process
    else:
        game_over(...)