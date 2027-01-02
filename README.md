# Datheon Python Programming Internship

Four Python terminal projects built for the Datheon internship.
They practise text handling, CSV and JSON files, and file management.

## Setup
Needs Python 3.10 or newer. No extra packages.

    git clone https://github.com/vandanakorlahalli/Datheon_Python_Programming_Internship.git
    cd Datheon_Python_Programming_Internship

## Task 1: Hangman
Guess a hidden word one letter at a time, with 6 lives.
Invalid and repeated guesses do not cost a life.

    python task1_hangman/hangman.py

Sample output:

    Wrong! Lives left: 5

## Task 2: Stock Portfolio Tracker
Shows profit and loss for your shares and saves portfolio_summary.csv.
Prices in prices.csv are sample values. If you enter the same symbol
twice, both purchases are kept. Type done to finish.

    python task2_portfolio/portfolio.py

Sample output:

    Invested 1500.00   Value 1650.00
    Total gain +10.00%

## Task 3: File Organizer
Sorts files into folders without replacing any file, and logs every move.
Use --preview to see the moves without making them.
Replace my_folder with the folder you want to sort.

    python task3_organizer/organizer.py my_folder --preview
    python task3_organizer/organizer.py my_folder

Sample output:

    notes.pdf -> Documents/notes_1.pdf
    Moved 1   Skipped 0   Errors 0

## Task 4: Terminal Assistant
Answers questions from faqs.json. Type help for topics or bye to exit.

    python task4_chatbot/chatbot.py

Sample conversation:

    You: when do i get my certificate?
    Bot: Certificates are reviewed and issued within 3-5 business days after your code review.

## What I learned
- How to use a set to remember guesses in Hangman and to compare words in the chatbot
- How to read and write CSV and JSON files in Python
- How to check user input so the program does not crash
- How to move files safely without overwriting them
- How to upload my projects to GitHub using Git

## What I would improve
- Add difficulty levels to Hangman
- Get live stock prices instead of sample prices
- Add an undo option to the File Organizer
- Make the chatbot understand small spelling mistakes