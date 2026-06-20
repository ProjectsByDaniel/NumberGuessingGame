# Number Guessing Game - Python 

## Overview

This is a simple Python command-line game where the computer randomly selects a number between 1 and 100, and the user tries to guess the number. After each guess, the program gives feedback to help the player get closer to the correct number.

## Features

* Random number generation between 1 and 100
* Input validation (handles non-numeric input)
* Range checking (ensures guesses are between 1 and 100)
* Feedback system:

  * “Too high”
  * “Too low”
  * Correct guess ends the game
    
## How It Works

* The program generates a random number using:

```python
random.randint(1, 100)
```

* The user is repeatedly prompted to guess the number.
* The program checks:

  * If the input is valid (integer)
  * If it is within range (1–100)
  * If it is higher, lower, or correct
* The game ends when the correct number is guessed.

## Example Gameplay

```
what is the number I'm thinking of? between 1 and 100 answer: 50
too high, please try again

what is the number I'm thinking of? between 1 and 100 answer: 25
too low, please try again

what is the number I'm thinking of? between 1 and 100 answer: 37
well done, you have guessed the correct number
```

## Concepts Used

* Python loops (`while True`)
* Conditionals (`if / elif`)
* Exception handling (`try / except`)
* User input handling
* Random number generation
