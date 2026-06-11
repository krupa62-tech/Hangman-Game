# Hangman Game

import random

# Create a list of predefined words
word_list = ["python", "computer", "engineer", "college", "machine"]

# Select a random word
secret_word = random.choice(word_list)

# Create an empty list to show guessed letters
guessed_word = ["_"] * len(secret_word)

# Variables
incorrect_guesses = 0
max_guesses = 6
guessed_letters = []

print("🎮 Welcome to Hangman Game!")
print("Guess the word one letter at a time.")
print("You have only 6 incorrect guesses.\n")

# Game loop
while incorrect_guesses < max_guesses and "_" in guessed_word:

    # Show current word status
    print("Word:", " ".join(guessed_word))
    print("Incorrect guesses left:", max_guesses - incorrect_guesses)
    print("Guessed letters:", guessed_letters)

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Check input validity
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.\n")
        continue

    # Check repeated guess
    if guess in guessed_letters:
        print("You already guessed this letter.\n")
        continue

    # Add guessed letter to list
    guessed_letters.append(guess)

    # Check if letter is in word
    if guess in secret_word:
        print("✅ Correct guess!")

        # Replace underscore with correct letter
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_word[i] = guess
    else:
        print("❌ Wrong guess!")
        incorrect_guesses += 1

    print()

# Step 6: Final result
if "_" not in guessed_word:
    print("🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("💀 Game Over!")
    print("The correct word was:", secret_word)