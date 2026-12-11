
import random

words = ["rock", "paper", "scissors", "shoot", "boom"]

secret_word = random.choice(words).lower()
guessed_letters = []
attempts = 6

print("Welcome to Hangman Game!")

while attempts > 0:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Attempts left:", attempts)

    if "_" not in display_word:
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").strip().lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

if attempts == 0:
    print("\nGame Over!")
    print("The word was:", secret_word)
