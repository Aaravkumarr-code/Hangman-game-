'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''

import random

# List of words
word_list = ["python", "apple", "house", "music", "tiger"]

# Select a random word
secret_word = random.choice(word_list)

guessed_letters = []
chances = 6

print("====== Hangman Game ======")
print("Guess the correct word!")
print("You have", chances, "wrong chances.\n")

while chances > 0:

    display = ""

    # Show guessed letters
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("Word:", display)

    # Check if word is completed
    if "_" not in display:
        print("\n🎉 Congratulations! You guessed the word.")
        break

    letter = input("Enter a letter: ").lower()

    # Check valid input
    if len(letter) != 1 or not letter.isalpha():
        print("Please enter only one alphabet.\n")
        continue

    # Check repeated letter
    if letter in guessed_letters:
        print("You already entered this letter.\n")
        continue

    guessed_letters.append(letter)

    # Wrong guess
    if letter not in secret_word:
        chances -= 1
        print("Wrong guess!")
        print("Remaining chances:", chances, "\n")

# Game Over
if chances == 0:
    print("\nGame Over!")
    print("The correct word was:", secret_word)