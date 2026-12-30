# 📘 Assignment: Hangman Game

## 🎯 Objective

Build the classic word-guessing game using Python strings, loops, conditionals, and user input. Practice managing game state and creating clear feedback for the player.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Initialize the Hangman game by selecting a secret word and preparing variables that track the player's progress and remaining incorrect guesses.

#### Requirements
Completed program should:

- Randomly select a secret word from a predefined list
- Store the letters guessed by the player
- Track the number of incorrect guesses
- Set a maximum number of incorrect guesses
- Display the current progress using underscores for unguessed letters

### 🛠️ Implement the Game Loop

#### Description
Create the main game loop so the player can continue guessing letters until they win or run out of attempts.

#### Requirements
Completed program should:

- Prompt the player to enter one letter per turn
- Reveal all matching letters in the secret word
- Update and display the remaining incorrect guesses
- End when the word is completely guessed or the attempts are exhausted
- Display a clear win or lose message
