
# 📘 Assignment: Hangman Game Challenge

## 🎯 Objective

Build a classic Hangman word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create a Python program that prepares a hidden word and tracks the player's remaining attempts.

#### Requirements
Completed program should:

- Store at least five words in a predefined list.
- Randomly select one word from the list.
- Display the hidden word using underscores and one space between letters.
- Start the player with a defined number of incorrect guesses remaining.

### 🛠️ Process Letter Guesses

#### Description
Allow the player to repeatedly guess letters and update the game display after each guess.

#### Requirements
Completed program should:

- Prompt the player to enter a letter.
- Accept one-letter guesses and handle repeated guesses without decreasing attempts twice.
- Reveal each matching letter in the hidden word.
- Decrease the remaining attempts after an incorrect guess.
- Display the player's current progress, such as `_ a _ g m a _`.

### 🛠️ Finish the Game

#### Description
Add clear win and lose outcomes to complete the game loop.

#### Requirements
Completed program should:

- End when the player reveals every letter in the hidden word.
- End when the player has no incorrect guesses remaining.
- Display a win message and the completed word when the player wins.
- Display a lose message and reveal the hidden word when the player loses.
