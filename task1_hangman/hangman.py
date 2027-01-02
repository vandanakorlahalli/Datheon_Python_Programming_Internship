import random
from pathlib import Path
GALLOWS = [
    r"""
  +---+
  |   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
=========""",
]

word_file = Path(__file__).parent / "words.txt"

if not word_file.exists():
    print("words.txt is missing. Put it next to hangman.py.")
    raise SystemExit

words = []
for w in word_file.read_text().lower().split():
    if w.isalpha() and 5 <= len(w) <= 9:
        words.append(w)

if not words:
    print("words.txt has no words of 5 to 9 letters.")
    raise SystemExit

def show_word(word, guessed):
    for letter in word:
        if letter in guessed:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print()
def play(words):
    word = random.choice(words)
    guessed = set()
    lives = 6

    while lives > 0:
        print(GALLOWS[6 - lives])
        show_word(word, guessed)

        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please type one letter.")
            continue

        if guess in guessed:
            print("You already tried that letter.")
            continue
        guessed.add(guess)

        if guess not in word:
            lives = lives - 1
            print("Wrong! Lives left:", lives)

        if set(word) <= guessed:
            print("You won! The word was", word)
            break

    if lives == 0:
        print(GALLOWS[6])
        print("You lost! The word was", word)


while True:
    play(words)
    again = input("Play again? (y/n): ").strip().lower()
    if again != "y":
        print("Goodbye!")
        break