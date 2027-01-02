# Datheon Python Programming Internship

Small Python programs that run in the terminal, built for my Datheon internship.

## Completed tasks
- Task 1: Hangman Word Guessing Game

## Task 1: Hangman
Guess the secret word one letter at a time. You lose after 6 wrong guesses.

Features:
- Random word (5 to 9 letters) from `words.txt`
- Gallows drawing for each mistake
- Invalid and repeated guesses do not cost a life
- Play again without restarting

### How to run
1. Install Python 3.10 or newer
2. Open a terminal in the project folder
3. Run `python task1_hangman\hangman.py`

### Sample output
```
c o m p u t e _
Guess a letter: r
You won! The word was computer
Play again? (y/n):
```

## What I learned and would improve
- I learned: how to use loops, sets, functions and file reading in Python, how to handle wrong input, and how to upload code with Git and GitHub.
- I would improve: add difficulty levels based on word length and save the best score in a file.