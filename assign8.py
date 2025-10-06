#Using python Create a hangman game

import random

# List of words to choose from
WORD_LIST = ['python', 'hangman', 'challenge', 'programming', 'function', 'variable']

def choose_word():
    """Randomly select a word from the list."""
    return random.choice(WORD_LIST)

def display_word(word, guessed_letters):
    """Return the current state of the word with guessed letters revealed."""
    return ' '.join([letter if letter in guessed_letters else '_' for letter in word])

def get_guess(guessed_letters):
    """Prompt user for a new guess and validate input."""
    while True:
        guess = input("Guess a letter: ").lower()
        if len(guess) == 1 and guess.isalpha() and guess not in guessed_letters:
            return guess
        else:
            print("Invalid guess. Try a single new letter.")

def play_game():
    """Main function to play hangman."""
    word = choose_word()
    guessed_letters = set()
    attempts_remaining = 6
    print("\nWelcome to Hangman!\n")

    while attempts_remaining > 0:
        print(f"\nWord: {display_word(word, guessed_letters)}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        print(f"Attempts remaining: {attempts_remaining}")
        
        guess = get_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
            if all(letter in guessed_letters for letter in word):
                print(f"\nCongratulations! You've guessed the word: {word}")
                return
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            attempts_remaining -= 1

    print(f"\nGame over! The word was: {word}")

# Run the game
    play_game()
