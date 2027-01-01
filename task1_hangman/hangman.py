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

word = "python"
guessed = set()
lives = 6

while lives > 0:
    print(GALLOWS[6 - lives])
    for letter in word:
        if letter in guessed:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print()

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