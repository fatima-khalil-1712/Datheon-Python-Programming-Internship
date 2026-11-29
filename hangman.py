import random

# ASCII Stages for 6 attempts
STAGES = [
    """
     _______
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    """,
    """
     _______
     |   |
     O   |
    /|\\  |
    /    |
         |
    """,
    """
     _______
     |   |
     O   |
    /|\\  |
         |
         |
    """,
    """
     _______
     |   |
     O   |
    /|   |
         |
         |
    """,
    """
     _______
     |   |
     O   |
     |   |
         |
         |
    """,
    """
     _______
     |   |
     O   |
         |
         |
         |
    """,
    """
     _______
     |   |
         |
         |
         |
         |
    """
]

words = ["python", "datheon", "developer", "internship", "hangman", "console", "laptop", "coding"]

secret_word = random.choice(words)
guessed_letters = set()
correct_letters = set()
mistakes = 0
max_mistakes = 6

print("=== HANGMAN GAME - Datheon Task 1 ===")

while mistakes < max_mistakes:
    display = ""
    for letter in secret_word:
        if letter in correct_letters:
            display += letter + " "
        else:
            display += "_ "

    print(STAGES[max_mistakes - mistakes])
    print(f"Word: {display}")
    print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
    print(f"Mistakes: {mistakes}/{max_mistakes}")

    if all(l in correct_letters for l in secret_word):
        print(f"\nVICTORY! You guessed '{secret_word}' correctly!")
        break

    guess = input("\nGuess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter single alphabet only.")
        continue

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. No penalty!")
        continue

    guessed_letters.add(guess)

    if guess in secret_word:
        correct_letters.add(guess)
        print(f"Good! '{guess}' is in the word.")
    else:
        mistakes += 1
        print(f"Wrong! '{guess}' not in word.")

else:
    print(STAGES[0])
    print(f"\nDEFEAT! The word was: {secret_word}")
