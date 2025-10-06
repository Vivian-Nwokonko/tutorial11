import random

def get_guess():
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) == 1 and guess.isalpha():
            return guess
        print("Invalid input. Please enter a single letter.")

def play_hangman():
    word_list = ["python", "hangman", "challenge", "code"]
    word = random.choice(word_list)
    guessed_letters = []
    tries = 6

    print("Welcome to Hangman!")
    
    while tries > 0:
        display_word = ''.join([letter if letter in guessed_letters else '_' for letter in word])
        print("Word:", display_word)
        print("Tries left:", tries)

        if '_' not in display_word:
            print("Congratulations! You guessed the word!")
            break

        guess = get_guess()

        if guess in guessed_letters:
            print("You already guessed that letter.")
        elif guess in word:
            guessed_letters.append(guess)
            print("Correct!")
        else:
            guessed_letters.append(guess)
            tries -= 1
            print("Wrong guess.")

    else:
        print("Game over! The word was:", word)

# Start the game
play_hangman()
           








     