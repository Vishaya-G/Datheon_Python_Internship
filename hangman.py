import random

stages = [
"""
  +---+
  |   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
=========
"""
]

words = []
file = open("words.txt", "r")
for line in file:
    word = line.strip().lower()
    if word.isalpha() and len(word) >= 4:
        words.append(word)
file.close()

secret = random.choice(words)

guessed = []
mistakes = 0

print("===== WELCOME TO HANGMAN =====")
print(stages[0])
print("_ " * len(secret))

while mistakes < 6:
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1:
        print("Please type only ONE letter.")
        continue

    if guess in guessed:
        print("You already guessed that! No penalty. Try again.")
        continue

    guessed.append(guess)

    if guess in secret:
        print("Correct!")
    else:
        print("Wrong!")
        mistakes = mistakes + 1

    print(stages[mistakes])

    display = ""
    for letter in secret:
        if letter in guessed:
            display = display + letter + " "
        else:
            display = display + "_ "
    print("Word:", display)
    print("Letters you guessed:", guessed)

    if "_" not in display:
        print("*****************************")
        print("   YOU WIN! Well done!")
        print("   The word was:", secret.upper())
        print("*****************************")
        break

if mistakes == 6:
    print("#############################")
    print("   GAME OVER!")
    print("   The word was:", secret.upper())
    print("#############################")