import random

# Predefined words
words = ["python", "apple", "computer", "school", "flower"]

# Select random word
secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("================================")
print("       HANGMAN GAME")
print("================================")

while wrong_guesses < max_attempts:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Guessed letters:", guessed_letters)
    print("Remaining attempts:", max_attempts - wrong_guesses)

    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You Won!")
        break

    guess = input("\nEnter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct Guess!")
    else:
        wrong_guesses += 1
        print("Wrong Guess!")

else:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing!")