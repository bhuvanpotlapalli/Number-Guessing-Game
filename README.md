# Guess the Number Game

A simple Python game where the player tries to guess a random integer between 1 and 100. The game gives feedback based on how close the guess is to the correct number.

## How to Play

1. The program picks a random number from 1 to 100.
2. The player makes a guess.
3. Rules:
   - If the guess is less than 1 or greater than 100, the program says **"OUT OF BOUNDS"**.
   - On the first guess:
     - If within 10 of the number → **"WARM"**
     - If further than 10 → **"COLD"**
   - On subsequent guesses:
     - If closer than the previous guess → **"WARMER"**
     - If further away → **"COLDER"**
   - When the guess equals the number, the program announces the correct guess and the total number of attempts.
4. After guessing correctly, the player can choose to play again.

## How to Run

Make sure you have Python 3.x installed. Run the script in your terminal or IDE:

```bash
python guessing_game.py

      